"""Offline production workflow. No commands are executed from project data."""
from hashlib import sha256
from pathlib import Path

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


def replay(history):
    latest = {}
    for row in history:
        if "workflow" not in row:
            continue
        event = row["workflow"]
        if (not isinstance(event, dict) or event.get("version") != 1
                or not isinstance(event.get("task"), str) or event["task"] not in STEPS
                or event.get("action") not in ("finish", "block", "unblock", "reopen")):
            raise ValueError("Unsupported workflow record")
        task = event["task"]
        if event["action"] == "reopen":
            invalid = {task}
            for name, (deps, _, _) in STEPS.items():
                if invalid.intersection(deps):
                    invalid.add(name)
            for name in invalid:
                latest.pop(name, None)
        elif event["action"] == "unblock":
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
        elif row["workflow"]["action"] == "block":
            task.update(status="blocked", reason=row["blocker"])
        else:
            try:
                valid = fingerprint(root, row["evidence"]) == row["workflow"]["sha256"]
            except (ValueError, OSError, RuntimeError):
                valid = False
            task.update(status="done" if valid else "stale", evidence=row["evidence"])
    ready = [k for k, v in tasks.items() if v["status"] == "ready"]
    issues = [k for k, v in tasks.items() if v["status"] in ("blocked", "stale")]
    status = "ready" if ready else "blocked" if issues else "review"
    suggestion = ("Work on " + ready[0] if ready else "Resolve " + issues[0] if issues
                  else "Inspect QA findings with owner. Publication disabled.")
    return dict(id=base["id"], brief=base["brief"], channel=base["channel"],
                revision=len(history), status=status, ready=ready, issues=issues,
                next=suggestion, tasks=tasks, budget_inr=0, publish=False)


def transition(root, base, history, args):
    if args.rev != len(history):
        raise ValueError("Stale revision. Read the plan again.")
    before = plan(root, base, history)
    task, action = args.task, args.action
    allowed = {"finish": ("ready",), "block": ("ready",),
               "unblock": ("blocked",), "reopen": ("done", "stale")}
    if task not in before["tasks"] or before["tasks"][task]["status"] not in allowed[action]:
        raise ValueError("Invalid transition. Inspect prerequisites and current task status.")
    event = dict(version=1, task=task, action=action)
    if action == "finish":
        event["sha256"] = fingerprint(root, args.evidence)
    elif not args.reason.strip() or args.evidence:
        raise ValueError("Provide --reason and omit --evidence for this action")
    row = dict(revision=args.rev + 1, workflow=event, done=f"{action} {task}",
               decision=args.reason, blocker=args.reason if action == "block" else "",
               evidence=args.evidence)
    after = plan(root, base, history + [row])
    if action == "finish" and after["tasks"][task]["status"] != "done":
        raise ValueError("Evidence changed during review")
    row["next"] = after["next"]
    return row, after
