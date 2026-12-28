"""Local production from an operator-reviewed brief, with immutable stage evidence."""
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import aura
import planner


def run(key, spec, until="qa", review=None, online=False, agent="", ticket=None):
    root = aura.project(key)
    if review:
        review = Path(review).absolute()
    raw = Path(spec).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    data = json.loads(raw.decode("utf-8-sig"))
    if data.get("review_required"):
        raise ValueError("Review the research ledger and narration before production")
    import script_desk as editorial
    if ("claims" in data) == ("beats" in data):
        raise ValueError("Supply either claims or a legacy beats brief")
    data.pop("_review", None)
    base, history = aura.state(key)
    if base.get("independent") and not ("researcher" in data and "claims" in data):
        raise ValueError("Independent projects require a researcher and claims")
    if (base["channel"], base["brief"]) != (data["channel"], data["brief"]):
        raise ValueError("Project and brief differ")
    if data["engine"] not in ("kokoro", "voxcpm2") or until not in planner.STEPS:
        raise ValueError("Unsupported engine or stop point")
    outputs, executed = {}, []
    assigned = bool(agent) or ticket is not None
    if assigned:
        target = planner.plan(root, base, history)["tasks"].get(until)
        if target is None:
            raise ValueError("Stage unavailable: " + until)
        planner.check_owner(target, agent, ticket)
    for stage in planner.steps_for(base, history):
        # These two siblings share the storyboard, not each other's output.
        if assigned and until == "assets" and stage == "voice":
            continue
        plan = planner.plan(root, base, history)
        task = plan["tasks"][stage]
        if plan["issues"] and not assigned:
            raise ValueError("Resolve planner issues: " + ", ".join(plan["issues"]))
        if task["status"] == "done":
            evidence = root / task["evidence"]
            record = aura.read(evidence)
            if record.get("spec") != digest or record.get("stage") != stage:
                raise ValueError("Different production spec or manual task. Use a new project.")
            folder = evidence.parent
            if not record["files"] or inventory(root, folder) != record["files"]:
                raise ValueError("Reopen changed stage: " + stage)
        elif (assigned and stage == until) or (not assigned and task["status"] == "ready"):
            folder = Path(tempfile.mkdtemp(prefix=stage+"-", dir=root))
            try:
                if stage=="research":
                    import field_media
                    base_dir = Path(spec).resolve().parent
                    if assigned and "researcher" in data and agent != data["researcher"]:
                        raise ValueError("Researcher must match the assigned agent")
                    if "claims" in data:
                        editorial.collect(data, base_dir, online, folder)
                    field_media.snapshot(data.get("claims", data.get("beats")), base_dir, folder)
                if stage == "factcheck" and review:
                    data["_review"] = aura.read(review)
                    if "researcher" in data:
                        import evidence_review
                        if assigned and data["_review"].get("reviewer") != agent:
                            raise ValueError("Reviewer must match the assigned agent")
                        ledger = aura.read(outputs["research"]/"ledger.json")
                        evidence_review.recheck(ledger, Path(spec).resolve().parent, online, folder)
                execute(stage, data, outputs, folder)
                files = inventory(root, folder)
                if not files:
                    raise ValueError("No output")
                evidence = folder / "evidence.json"
                aura.save(evidence, dict(stage=stage, spec=digest, files=files))
                if assigned:
                    # A sibling may have committed while this worker was rendering.
                    base, history = aura.state(key)
                    planner.check_owner(planner.plan(root, base, history)["tasks"][stage], agent, ticket)
                args = SimpleNamespace(task=stage, action="finish", rev=len(history), agent=agent, ticket=ticket,
                                       reason="Local preview", evidence=evidence.relative_to(root).as_posix())
                row, plan = planner.transition(root, base, history, args)
                row["at"] = aura.now()
                aura.save(root/"checkpoints"/f"{row['revision']:08}.json", row)
                history.append(row)
                executed.append(stage)
            except Exception as exc:
                raise ValueError(f"{stage} failed. Check plan and retry. {exc}") from exc
        else:
            raise ValueError("Stage unavailable: " + stage)
        outputs[stage] = folder
        if stage == "factcheck" and review and aura.read(folder/"factcheck.json") != aura.read(review):
            raise ValueError("Changed review. Reopen factcheck before continuing.")
        if stage == "script" and (folder/"script.json").exists():
            data["beats"] = aura.read(folder/"script.json")
        if stage == until:
            break
    return dict(id=key, artifacts={k:str(v) for k,v in outputs.items()}, executed=executed, revision=len(history), next=plan["next"],
                preview=str(outputs["edit"]/"preview.mp4") if "edit" in outputs else None,
                publish=False)


def revise(old, new, spec, until="qa", review=None, online=False):
    """Produce an edited, freshly checked brief as a new project and report what it reused.

    New wording needs its own evidence, so the fact check runs as for any brief. The old
    project is never touched. Repeat the command to resume after fixing a blocked stage.
    """
    data = json.loads(Path(spec).read_text(encoding="utf-8-sig"))
    base, _ = aura.state(old)
    if (base["channel"], base["brief"]) != (data["channel"], data["brief"]):
        raise ValueError("Keep the channel and brief of the project being revised")
    if old == new:
        raise ValueError("Choose a new project ID. The previous version is kept for comparison.")
    if not aura.project(new).exists():
        aura.create(SimpleNamespace(id=new, channel=data["channel"], brief=data["brief"],
                                    independent=base.get("independent", False)))
    if base.get("independent") and not aura.state(new)[0].get("independent"):
        raise ValueError("Use an independent project for this revision")
    result = run(new, spec, until, review, online)
    result.update(previous=old, changes=compare(old, result["artifacts"]))
    return result


def compare(old, artifacts):
    """Which scenes of the new cut are byte-identical to the previous one."""
    root = aura.project(old)
    done = planner.replay(aura.state(old)[1])
    if "scenes" not in done or "scenes" not in artifacts:
        return None
    path = (root/done["scenes"]["evidence"]).parent/"render.json"
    if not path.is_file():
        return None
    earlier = {r["id"]:r["sha256"] for r in aura.read(path).get("scenes", [])}
    rows = aura.read(Path(artifacts["scenes"])/"render.json").get("scenes", [])
    return dict(unchanged=[r["id"] for r in rows if earlier.get(r["id"]) == r["sha256"]],
                changed=[r["id"] for r in rows if earlier.get(r["id"]) != r["sha256"]])


def inventory(root, folder):
    return {p.relative_to(folder).as_posix(): planner.fingerprint(root, p.relative_to(root).as_posix())
            for p in folder.rglob("*") if p.is_file() and p != folder/"evidence.json"}


def voice_profile(data):
    """Channel voice profile, with the reviewed brief allowed to override it."""
    profile = dict(aura.read(aura.ROOT/"channels"/(data["channel"]+".json")).get("voice") or {})
    override = data.get("voice") or {}
    if not isinstance(override, dict):
        raise ValueError("Brief voice must be an object")
    profile.update(override)
    return profile


def execute(stage, data, prev, out):
    import director
    beats = data.get("beats", data.get("claims"))
    if stage == "research":
        if not isinstance(beats, list) or not 1 <= len(beats) <= 30:
            raise ValueError("Expected 1–30 beats")
        import fieldwork
        if "claims" not in data:
            fieldwork.validate(data)
        aura.save(out/"ledger.json", data)
    elif stage == "factcheck":
        import script_desk as editorial
        editorial.check(aura.read(prev["research"]/"ledger.json"), data.get("_review"), out)
    elif stage == "script":
        import script_desk as editorial
        ledger = aura.read(prev["research"]/"ledger.json")
        beats = editorial.write(ledger, aura.read(prev["factcheck"]/"factcheck.json"))
        aura.save(out/"draft.json", beats)
        import creative
        lines = director.parse(out/"draft.json")
        board, voice, _ = director.plan(data["channel"], lines)
        import direction
        for cue,beat in zip(voice,beats,strict=True):
            for key in ("delivery","pause_ms"):
                if key in beat:
                    cue[key] = beat[key]
            cue["text"] = direction.pronounce(cue["text"], data.get("pronunciations",{}))
        direction.validate(voice)
        creative.direct(board, beats)
        import field_media
        field_media.plan(board,beats)
        editorial.save_script(out, beats, board, voice, voice_profile(data), data["engine"])
    elif stage == "storyboard":
        if (prev["script"]/"board.json").exists():
            for name in ("board.json", "voice.json"):
                aura.save(out/name, aura.read(prev["script"]/name))
        else:
            # Regenerate direction only for pre-v2 projects.
            import creative, direction, field_media
            board, voice, _ = director.plan(data["channel"], director.parse(prev["script"]/"script.json"))
            for cue, beat in zip(voice, beats, strict=True):
                cue.update({k:beat[k] for k in ("delivery","pause_ms") if k in beat})
                cue["text"] = direction.pronounce(cue["text"], data.get("pronunciations", {}))
            direction.validate(voice)
            creative.direct(board, beats)
            field_media.plan(board, beats)
            aura.save(out/"board.json", board)
            aura.save(out/"voice.json", voice)
    elif stage == "voice":
        import direction
        import scene_cache
        direction.render(data["engine"], prev["storyboard"]/"voice.json", out/"takes",
                         profile=voice_profile(data), cache=scene_cache.default())
        if "screenplay" in data or "hook_options" in beats[0]:
            import screenwriting
            lines = [v["text"].strip() for v in aura.read(prev["storyboard"]/"voice.json")]
            timed, _, score = director.plan(data["channel"],lines,out/"takes")
            screenwriting.score(aura.read(prev["storyboard"]/"board.json"),timed,score)
            aura.save(out/"sound-preview.json",score)
    else:
        finish(stage, data, prev, out)


def finish(stage, data, prev, out):
    import subprocess
    import director
    import production
    import creative
    import sound_design
    import voice_edit
    if stage != "assets":
        takes = prev["voice"]/"takes"
    if stage == "assets":
        ideas = aura.read(prev["storyboard"]/"board.json")
        pending = [s["id"] for s in ideas["shots"] if s["visual"]=="pending"]
        if pending:
            raise ValueError("Supply approved visuals for " + ", ".join(pending))
        layers = [s.get("plate") or creative.layer(s["visual"], data["channel"]) for s in ideas["shots"]]
        origin = [b["media"] for b in data["beats"] if "media" in b] or "AURA procedural illustrations"
        if any(layer["kind"]=="documentary" for layer in layers):
            import documentary
            origin = documentary.prepare(aura.ROOT/"inbox",out,layers)
        aura.save(out/"assets.json", dict(layers=layers, origin=origin))
    elif stage == "scenes":
        lines = [cue["text"].strip() for cue in aura.read(prev["storyboard"]/"voice.json")]
        board, _, score = director.plan(data["channel"], lines, takes)
        layers = aura.read(prev["assets"]/"assets.json")["layers"]
        ideas = aura.read(prev["storyboard"]/"board.json")
        spec = creative.timeline(ideas, board, layers)
        import asset_factory
        import scene_cache
        cache = scene_cache.default()
        asset_factory.materialize(spec,out,cache=cache)
        if any(layer["kind"]=="field" for layer in layers):
            import field_media
            field_media.snapshot(data["beats"],prev["research"],out)
        if any(layer["kind"]=="documentary" for layer in layers):
            import documentary
            documentary.stage(prev["assets"],out)
            documentary.score_shots(board,layers,score)
        if any(layer["kind"]=="bench" for layer in layers):
            import workbench
            workbench.sound(spec,score)
        # Specialized scorers index one default cue per shot. Apply the writer's
        # sparse score only afterwards, so a deliberate silent beat stays silent.
        if "screenplay" in data or "hook_options" in data["beats"][0] or not any(
                layer["kind"] in ("documentary","bench") for layer in layers):
            import screenwriting
            screenwriting.score(ideas,board,score)
        aura.save(out/"timeline.json", spec)
        aura.save(out/"visual-review.json", creative.inspect(spec,out))
        aura.save(out/"sound.json", score)
        aura.save(out/"render.json", production.render(out/"timeline.json", out/"silent.mp4", cache=cache))
    elif stage == "mix":
        sound_design.mix(prev["scenes"]/"sound.json", takes, out/"mix")
    elif stage == "edit":
        subprocess.run(["ffmpeg","-v","error","-n","-i",prev["scenes"]/"silent.mp4",
                        "-i",prev["mix"]/"mix"/"master.wav","-map","0:v","-map","1:a",
                        "-c:v","copy","-c:a","aac","-b:a","224k","-movflags","+faststart",
                        out/"preview.mp4"], check=True)
    elif stage == "qa":
        clip = prev["edit"]/"preview.mp4"
        streams = json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams",
                                                     "-of","json",clip]))["streams"]
        video, audio = streams
        expected = aura.read(prev["scenes"]/"sound.json")["seconds"]
        stats = voice_edit.measure(clip)
        if ((video["width"], video["height"], audio["sample_rate"]) != (720,1280,"48000")
                or any(abs(float(s["duration"])-expected)>.05 for s in streams)
                or abs(stats["lufs"]+16)>1 or stats["true_peak_dbtp"]>0):
            raise ValueError("Preview failed technical checks")
        aura.save(out/"review.json", dict(seconds=expected, audio=stats, publish=False,
                  pending=["Watch visuals and listen to narration", "Confirm claims and rights"]))
