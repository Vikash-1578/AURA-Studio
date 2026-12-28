"""Offline production workflow. No commands are executed from project data."""
from hashlib import sha256
from pathlib import Path
import re

# Topological order also determines which ready task is suggested first.
STEPS = {
    "research": ((), "Researcher", "Collect sources and flag unsupported claims."),
    "factcheck": (("research",), "Fact checker", "Check claims against evidence and resolve conflicts."),
    "script": (("factcheck",), "Writer", "Write each line with sources, visual, camera, voice and pause."),
    "storyboard": (("script",), "Director", "Plan shots, timing and transitions."),
    "voice": (("storyboard",), "Voice editor", "Prepare authorised narration with timings."),
    "assets": (("storyboard",), "Art director", "Record asset rights and continuity."),
    "scenes": (("assets", "voice"), "Animator", "Render scenes against narration timings."),
    "mix": (("scenes", "voice"), "Sound editor", "Align cleared cues and check speech clarity."),
    "edit": (("scenes", "mix"), "Editor", "Export the assembled local preview."),
    "qa": (("edit",), "Reviewer", "Inspect picture, audio, claims and rights. Record findings."),
}


# Instructions for the host AI. These describe deliverables, not automatic approval.
DELIVERABLES = {
    "research": "Source ledger, supporting passages and unresolved questions.",
    "factcheck": "Independent verdict per claim with reasons. Block unsupported claims.",
    "script": "Source-linked narration, shot and delivery directions for each line.",
    "storyboard": "Ordered shot plan with camera, timing, transitions and voice cues.",
    "voice": "Directed dialogue takes and timings. Flag uncertain pronunciations.",
    "assets": "Shot-specific visuals, origins, licences and continuity notes.",
    "scenes": "Rendered scenes aligned to the dialogue and the approved assets.",
    "mix": "Dialogue and effects mix with levels and sync checked.",
    "edit": "Local assembled preview. Preserve previous versions.",
    "qa": "Picture, audio, facts and rights findings for owner review. Do not publish.",
}


def fingerprint(root, name):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Provide a project-relative evidence file")
    rel = Path(name)
    if rel.anchor or ".." in rel.parts or ":" in name:
        raise ValueError("Evidence must stay inside the project")
    path = root / rel
    if (path.resolve() != path or not path.is_file() or not path.stat().st_size
            or rel.parts[0].lower() in {"checkpoints", "memory", "project.json"}):
        raise ValueError("Expected nonempty project evidence outside internal records")
    digest = sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def agent_id(name):
    if not isinstance(name, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,47}", name):
        raise ValueError("Use a short agent ID, e.g. codex-1")
    return name


def replay(history):
    latest = {}
    for row in history:
        if "workflow" not in row:
            continue
        event = row["workflow"]
        if (not isinstance(event, dict) or event.get("version") != 1
                or not isinstance(event.get("task"), str) or event["task"] not in STEPS
                or event.get("action") not in ("finish", "block", "unblock", "reopen",
                                               "claim", "handoff", "recover", "release")):
            raise ValueError("Unsupported workflow record")
        task = event["task"]
        if event["action"] == "reopen":
            invalid = {task}
            for name, (deps, _, _) in STEPS.items():
                if invalid.intersection(deps):
                    invalid.add(name)
            for name in invalid:
                latest.pop(name, None)
        elif event["action"] in ("unblock", "release"):
            latest.pop(task, None)
        else:
            latest[task] = row
    return latest


def steps_for(base, history):
    latest = replay(history)
    if base.get("workflow_version", 1) == 1 and "script" in latest and "factcheck" not in latest:
        legacy = dict(STEPS)
        legacy.pop("factcheck")
        legacy["script"] = (("research",), "Writer", "Legacy script predates fact checking.")
        return legacy
    return STEPS


def plan(root, base, history):
    latest = replay(history)
    tasks = {}
    for name, (deps, role, instruction) in steps_for(base, history).items():
        waiting = [d for d in deps if tasks[d]["status"] != "done"]
        task = tasks[name] = dict(role=role, instruction=instruction, requires=deps)
        row = latest.get(name)
        if waiting:
            task.update(status="waiting", waiting_for=waiting)
        elif not row:
            task.update(status="ready")
        elif row["workflow"]["action"] in ("claim", "handoff", "recover"):
            task.update(status="active", owner=agent_id(row["workflow"]["owner"]),
                        ticket=row["revision"], note=row["decision"],
                        deliverable=DELIVERABLES[name],
                        downstream=[k for k,(parents,_,_) in STEPS.items() if name in parents],
                        inputs={d: tasks[d]["evidence"] for d in deps})
        elif row["workflow"]["action"] == "block":
            task.update(status="blocked", reason=row["blocker"])
        else:
            try:
                valid = fingerprint(root, row["evidence"]) == row["workflow"]["sha256"]
            except (ValueError, OSError, RuntimeError):
                valid = False
            task.update(status="done" if valid else "stale", evidence=row["evidence"])
            if row["workflow"].get("agent"):
                task["completed_by"] = row["workflow"]["agent"]
    active = {k: v["owner"] for k,v in tasks.items() if v["status"] == "active"}
    ready = [k for k, v in tasks.items() if v["status"] == "ready"]
    issues = [k for k, v in tasks.items() if v["status"] in ("blocked", "stale")]
    status = "ready" if ready else "blocked" if issues else "active" if active else "review"
    suggestion = ("Work on " + ready[0] if ready else "Resolve " + issues[0] if issues
                  else "In progress: " + ", ".join(f"{k} ({v})" for k,v in active.items()) if active
                  else "Inspect QA findings with owner. Publication disabled.")
    return dict(id=base["id"], brief=base["brief"], channel=base["channel"],
                revision=len(history), status=status, ready=ready, issues=issues, active=active,
                next=suggestion, tasks=tasks, budget_inr=0, publish=False)


def check_owner(task, agent, ticket):
    if (task["status"] != "active" or task["owner"] != agent_id(agent)
            or task["ticket"] != ticket):
        raise ValueError("Task owner or ticket changed. Read the plan again.")


def transition(root, base, history, args):
    if args.rev != len(history):
        raise ValueError("Stale revision. Read the plan again.")
    before = plan(root, base, history)
    task, action = args.task, args.action
    allowed = {"finish": ("ready","active"), "block": ("ready","active"),
               "claim": ("ready",), "handoff": ("active",),
               "recover": ("active",), "release": ("active",),
               "unblock": ("blocked",), "reopen": ("done", "stale")}
    if task not in before["tasks"] or before["tasks"][task]["status"] not in allowed[action]:
        raise ValueError("Invalid transition. Inspect prerequisites and current task status.")
    event = dict(version=1, task=task, action=action)
    current = before["tasks"][task]
    agent = getattr(args, "agent", "")
    ticket = getattr(args, "ticket", None)
    target = getattr(args, "target", "")
    if target and action != "handoff":
        raise ValueError("Use a target only for handoff")
    if current["status"] == "active":
        if action == "recover":
            if current["ticket"] != ticket:
                raise ValueError("Recovery requires the current ticket")
            event.update(owner=agent_id(agent), previous=current["owner"])
        else:
            check_owner(current, agent, ticket)
            if action == "handoff":
                if agent == target:
                    raise ValueError("Choose a different recipient")
                event["owner"] = agent_id(target)
        event.update(agent=agent, ticket=ticket)
    elif action == "claim" and ticket is None:
        event["owner"] = agent_id(agent)
    elif agent or ticket is not None or action == "claim":
        raise ValueError("Claim a ready task before working as an agent")
    if task == "factcheck" and "owner" in event:
        author = before["tasks"]["research"].get("completed_by", "")
        if author.casefold() == event["owner"].casefold():
            raise ValueError("Assign fact checking to a different agent from the researcher")
    if action == "finish":
        event["sha256"] = fingerprint(root, args.evidence)
    elif (action != "claim" and not args.reason.strip()) or args.evidence:
        raise ValueError("Provide --reason and omit --evidence for this action")
    row = dict(revision=args.rev + 1, workflow=event, done=f"{action} {task}",
               decision=args.reason, blocker=args.reason if action == "block" else "",
               evidence=args.evidence)
    after = plan(root, base, history + [row])
    if action == "finish" and after["tasks"][task]["status"] != "done":
        raise ValueError("Evidence changed during review")
    row["next"] = after["next"]
    return row, after
