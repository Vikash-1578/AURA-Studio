"""Evidence-backed local dashboard. Only explicitly registered test suites run."""
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
import platform
import re
import subprocess
from subprocess import run as run_tests
import sys
import tempfile

# Each entry names a reviewed unittest module and any extra input files.
def lesson_files(name):
    return ("academy.py","rolling.py","production.py","animation.py","studies.py","motion.py","night_art.py",
            "learning.py","test_practice.py") + tuple("skills/"+name+"/"+f for f in (
        "SKILL.md","skill.json","scripts/render.py","examples/scene.json","templates/review.json",
        "benchmarks/checks.json","references/model.md","memory/lessons.md",
        "troubleshooting/checks.md","tests/verify.txt"))


SUITES = {
    'visual-continuity': ("test_continuity", ("reel/continuity.py", "reel/firefly.py", "reel/illustrate.py", "reel/casting.py", "reel/__init__.py", "reel/draw.py")),
    "illustration": ("test_illustration", ("reel/illustrate.py", "reel/light_art.py", "reel/casting.py", "reel/__init__.py")),
    "visual-research": ("test_scout", ("reel/commons.py", "reel/vision.py", "reel/scout.py", "reel/casting.py", "reel/__init__.py")),
    "visual-casting": ("test_casting", ("reel/casting.py", "reel/__init__.py", "reel/draw.py", "fieldwork.py")),
    "prompts": ("test_prompts", ("prompts/__init__.py","prompts/README.md","prompts/INDEX.md") + tuple("prompts/cards/"+f+".txt" for f in ("paper","casefile","map","money-brands","money-cartoon","money-charts","money-cinema","money-flow","money-papers","money-sketch","tech-ai","tech-code","tech-data","tech-git","tech-hardware","tech-quiz","tech-retro","tech-screen","tech-security","tech-system","tech-terminal","tech-title","tech-tools","tech-web"))),
    "toon": ("test_toon", ("toon/__init__.py","toon/kit.js","toon/cast.js","toon/moves.js","toon/places.js","toon/skins.js","toon/page.html","toon/parts.json","toon/examples/demo.json","toon/examples/story.json","papercraft/__init__.py","papercraft/engine.js","voice.py")),
    "tech": ("test_tech", ("tech/__init__.py","tech/kit.js","money/__init__.py","money/kit.js","papercraft/__init__.py","papercraft/engine.js","papercraft/stock.py","papercraft/sound.py") + tuple(
        "tech/"+f+"/"+n for f in ("code", "terminal", "screen", "ai", "system", "tools", "data", "security", "hardware", "git", "quiz", "retro", "web", "title") for n in ("shots.js","page.html","family.json","examples/demo.json"))),
    "money": ("test_money", ("money/__init__.py","money/kit.js","mapfilm/__init__.py","papercraft/__init__.py","papercraft/engine.js","papercraft/stock.py","papercraft/sound.py") + tuple(
        "money/"+f+"/"+n for f in ("charts","papers","cinema","cartoon","brands","flow","sketch") for n in ("shots.js","page.html","family.json","examples/demo.json"))),
    "mapfilm": ("test_mapfilm", ("mapfilm/__init__.py","mapfilm/core.js","mapfilm/relief.js","mapfilm/travel.js","mapfilm/places.js","mapfilm/world.js","mapfilm/examples/nine.json","mapfilm/page.html",
        "mapfilm/borders-india.js","mapfilm/borders-world.js","mapfilm/package.json","mapfilm/package-lock.json","mapfilm/examples/thirty.json",
        "papercraft/__init__.py","papercraft/engine.js","papercraft/stock.py","papercraft/sound.py")),
    "casefile": ("test_casefile", ("casefile/__init__.py","casefile/shots.js","casefile/more.js","casefile/lab.js","casefile/examples/lab.json","casefile/examples/cooper-more.json","casefile/page.html",
        "casefile/examples/cooper.json","papercraft/__init__.py","papercraft/engine.js","papercraft/sound.py")),
    "papercraft": ("test_papercraft", ("papercraft/__init__.py","papercraft/stock.py","papercraft/transitions.py","papercraft/fonts.py",
        "papercraft/sound.py","papercraft/engine.js","papercraft/styles.js","papercraft/more.js","papercraft/craft.js","papercraft/play.js","papercraft/examples/apollo-play.json","papercraft/examples/apollo-craft.json","papercraft/examples/apollo.json","papercraft/page.html",
        "papercraft/package.json","papercraft/package-lock.json","papercraft/examples/cooper.json")),
    "channel-economics": ("test_console", ("studio_console.py","production_benchmark.py","test_console.py")),
    "studio-console": ("test_console", ("studio_console.py","test_console.py")),
    "physics-lighting": ("test_physics", ("aura_physics.py","cinematic_fx.py",
        "world_cycles.py","asset_factory.py","examples/physics.txt","examples/lighting.txt")),
    "scene-geometry": ("test_scene_geometry", ("scene_geometry.py","environment_sets.py",
        "world_cycles.py","asset_factory.py","aura.py","environment-library/workshop.json",
        "factory-library/mug.json","examples/sets.txt","examples/gallery.txt","examples/workshop.txt")),
    "asset-designer": ("test_asset_design", ("asset_design.py","asset_factory.py","world_cycles.py",
        "surface_nodes.py","factory-library/camera.json","factory-library/vase.json","factory-library/flask.json")),
    "asset-factory": ("test_asset_factory", ("asset_factory.py", "world_cycles.py", "aura.py",
        "creative.py", "script_desk.py", "orchestrator.py", "plates.py", "examples/factory.txt",
        "examples/observatory.json", "factory-library/observatory.json")),
    "gpu-workbench": ("test_workbench", ("workbench.py","bench_mesh.py","bench_shader.py","bench_rig.py","bench_cycles.py","bench_props.py","render_product.py",
        "creative.py","production.py","orchestrator.py","sound_design.py","script_desk.py",
        "examples/desk/gpu.json","examples/desk/gpu-review.json","examples/desk/msi.txt",
        "examples/desk/asus.txt","requirements-workbench.txt")),
    "script-desk": ("test_script_desk", ("script_desk.py","orchestrator.py","planner.py","studio_review.py",
        "art_direction.py","fieldwork.py","creative.py","production.py","references/index.md",
        "examples/desk/brief.json","examples/desk/review.json","examples/desk/shop.json",
        "examples/desk/shop-review.json","examples/desk/time.txt","examples/desk/geometry.txt",
        "examples/desk/faq.txt","examples/desk/coach.txt","examples/desk/sec.txt")),
    "field-production": ("test_repairs", ("fieldwork.py","field_media.py","story.py","creative.py",
        "production.py","orchestrator.py","research.py","video_analysis.py","skills/documentary/scripts/assets.py",
        "examples/dyatlov.json","aura_mcp.py","requirements-mcp.txt")),
    "cinema": ("test_cinema", ("cinema.py", "inspection.py", "mapping.py", "plates.py",
               "production.py", "motion.py", "night_art.py", "animation.py",
               "examples/dyatlov-concept-b.json", "examples/roopkund-sequence.json",
               "references/cinematography.md")),
    "engines": ("test_sets", ("set3d.py", "set_builder.py", "hyperframes_plate.py",
                "examples/sets/night-slope.json", "examples/sets/lake-shore.json")),
    "topic-research": ("test_topic_lab", ("topic_lab.py","research.py","orchestrator.py","examples/apollo-notes.json")),
    "documentary": ("test_documentary", ("documentary.py","doc_art.py","apollo_scene.py",
                    "creative.py","director.py","production.py","orchestrator.py","sound_design.py",
                    "motion.py","night_art.py","voice.py","direction.py","examples/footprint.json",
                    "skills/documentary/skill.json","skills/documentary/SKILL.md",
                    "skills/documentary/scripts/assets.py","skills/documentary/references/sources.md")),
    "animation-lab": ("test_animation_lab", ("animation_lab.py","tide.py","tide_blender.py",
                      "production.py","motion.py","night_art.py","animation.py","requirements-lab.txt",
                      "skills/animation-lab/skill.json","skills/animation-lab/SKILL.md",
                      "skills/animation-lab/examples/flat.json","skills/animation-lab/examples/full.json",
                      "skills/animation-lab/scripts/render.py","skills/animation-lab/benchmarks/local.json")),
    "visual-lab": ("test_visual_lab", ("visual_lab.py","lab_run.py","orbit_study.py","video_analysis.py",
                   "production.py","night_art.py","animation.py","motion.py","requirements-lab.txt",
                   "skills/visual-lab/SKILL.md","skills/visual-lab/skill.json",
                   "skills/visual-lab/examples/scene.json","skills/visual-lab/scripts/benchmark.py")),
    "shot-direction": ("test_creative", ("creative.py","motifs.py","director.py","production.py",
                          "orchestrator.py","eclipse.py","studies.py","night_art.py","motion.py",
                          "animation.py","examples/biz-direction.txt","examples/eclipse.json")),
    "orchestrator": ("test_orchestrator", ("orchestrator.py","eclipse.py","examples/eclipse.json",
                      "production.py","director.py","direction.py","sound_design.py","voice_edit.py",
                      "voice.py","studies.py","night_art.py","motion.py","animation.py","creative.py","motifs.py")),
    "experiment-lab": ("test_experiments", ("experiments.py","experiment_view.py","video_analysis.py",
                                          "research.py","examples/cut-experiment.json")),
    "research": ("test_research", ("research.py","research_view.py","video_analysis.py","academy.py","learning.py")),
    "skill-factory": ("test_academy", ("academy.py","learning.py","production.py","rolling.py")),
    "rolling-disc": ("test_disc",lesson_files("rolling-disc")),
    "easing-curves": ("test_easing",lesson_files("easing-curves")),
    "lab-3d": ("test_lab3d", ("lab3d.py", "speaker_scene.py", "pulse_finish.py", "product.py",
                              "sound_design.py", "voice_edit.py", "night_art.py","examples/pulse-sound.json",
                              "pulse_view.py","pulse_view.html")),
    "editorial-graphics": ("test_editorial", ("editorial.py", "production.py", "motion.py", "night_art.py",
                            "animation.py", "examples/can-story.json", "examples/can-sound.json",
                            "examples/zest-cover.jpg", "examples/zest-tab.jpg")),
    "animation": ("test_animation", ("animation.py", "studies.py", "motion.py", "production.py",
                                       "night_art.py", "lunar_art.py", "examples/motion-atlas.json", "examples/atlas-sound.json")),
    "creative-director": ("test_director", ("director.py", "board_view.py", "planner.py", "channels/veriova.json", "channels/biz-blitz.json", "examples/margin.txt", "examples/moon-hindi.json")),
    "sound-design": ("test_sound_design", ("sound_design.py", "voice_edit.py", "examples/moon-sound.json", "examples/moon-hindi.json")),
    "voice-signal": ("test_voice_signal", ("direction.py", "director.py", "sound_design.py",
                     "voice_edit.py", "voice.py", "orchestrator.py")),
    "voice-quality": ("test_voice_qa", ("voice_qa.py", "voice.py", "direction.py", "voice_edit.py")),
    "voice-direction": ("test_direction", ("voice.py", "voice_edit.py", "direction.py", "scene_cache.py", "examples/direction.json")),
    "voice-engineering": ("test_voice_edit", ("voice_edit.py",)),
    "voice-export": ("test_voice", ("voice.py", "requirements-voice.txt")),
    "product-3d": ("test_product", ("product.py", "blender_product.py", "can_label.py",
                                   "night_art.py", "product_finish.py", "examples/zest.json")),
    "scene-reuse": ("test_scene_cache", ("scene_cache.py", "production.py", "direction.py", "asset_factory.py",
                    "orchestrator.py", "examples/night-mail.json")),
    "production": ("test_production", ("production.py", "scene_cache.py", "night_art.py", "animation.py", "motion.py", "examples/night-mail.json")),
    "motion-graphics": ("test_motion", ("production.py", "night_art.py", "animation.py", "motion.py", "lunar_art.py",
                                        "examples/moon-phases.json")),
    "video-analysis": ("test_video_analysis", ("video_analysis.py", "timeline_view.py")),
    "learning": ("test_learning", ("learning.py", "references/index.md")),
    "hardware": ("test_hardware", ("hardware.py",)),
    "project-handoff": ("test_aura", ("skills/project-handoff/SKILL.md",
                                     "skills/project-handoff/skill.json")),
    "memory": ("test_memory", ("test_aura.py",)),
    "production-planner": ("test_planner", ("test_aura.py",)),
    "skill-discovery": ("test_skills", ("skills/project-handoff/skill.json",
                                      "skills/project-handoff/SKILL.md")),
}


def inputs(root, key):
    suite, extras = SUITES[key]
    names = ("aura.py", "planner.py", "capabilities.py", suite + ".py",
             "channels/veriova.json", "channels/biz-blitz.json") + extras
    hashes = {}
    for name in names:
        path = root / name
        if path.resolve() != path or not path.is_file():
            raise ValueError("Missing or redirected input: " + name)
        hashes[name] = sha256(path.read_bytes()).hexdigest()
    return dict(files=hashes, python=platform.python_version(),
                system=platform.system(), architecture=platform.machine())


def report_path(root, key):
    path = root / ".aura-local" / "checks" / (key + ".json")
    if path.resolve() != path:
        raise ValueError("Redirected check path")
    return path


def run_suite(root, key):
    before = inputs(root, key)
    suite = SUITES[key][0]
    command = [sys.executable, "-m", "unittest", "-v", suite]
    skipped = 0
    try:
        result = run_tests(command, cwd=root, capture_output=True, timeout=120,
                                encoding="utf-8", errors="replace")
        log = result.stderr.strip()
        # A run that only skipped tests ends "OK (skipped=2)". That is missing evidence,
        # not a failure, so read the summary instead of matching a bare OK.
        summary = re.fullmatch(r"OK(?: \((.*)\))?", log.rsplit("\n", 1)[-1].strip())
        notes = (summary[1] or "") if summary else ""
        skipped = int(re.search(r"skipped=(\d+)", notes)[1]) if "skipped=" in notes else 0
        passed = (result.returncode == 0 and bool(summary)
                  and not re.search(r"unexpected|failures|errors", notes))
    except subprocess.TimeoutExpired:
        log, passed = "Timed out after 120 seconds", False
    match = re.search(r"^Ran (\d+) tests? in ", log, re.MULTILINE)
    count = int(match[1]) if match else 0
    passed = bool(passed and count and before == inputs(root, key))
    record = dict(id=key, schema=1, inputs=before, passed=passed, tests=count,
                  skipped=skipped, at=datetime.now(timezone.utc).isoformat(),
                  suite=suite, log=log)
    path = report_path(root, key)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        name = stream.name
        stream.write(json.dumps(record, indent=2).encode())
        stream.flush()
        os.fsync(stream.fileno())
    try:
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def inspect(root, key):
    row = dict(id=key, level="L0", status="unregistered", next="Register a reviewed test suite")
    if key not in SUITES:
        return row
    row.update(next="python aura.py verify " + key)
    try:
        current = inputs(root, key)
    except (ValueError, OSError, RuntimeError) as exc:
        return dict(row, status="missing-input", detail=str(exc))
    row.update(level="L2", status="untested")
    try:
        path = report_path(root, key)
        if not path.exists():
            return row
        record = json.loads(path.read_text(encoding="utf-8"))
        if (not isinstance(record, dict) or record.get("schema") != 1
                or record["id"] != key or record["suite"] != SUITES[key][0]
                or type(record["passed"]) is not bool or type(record["tests"]) is not int
                or not isinstance(record["log"], str)):
            raise ValueError("Invalid evidence")
        datetime.fromisoformat(record["at"])
        row.update(evidence=path.relative_to(root).as_posix(), checked=record["at"],
                   tests=record["tests"])
        if current != record["inputs"]:
            return dict(row, status="stale")
        if not record["passed"]:
            return dict(row, status="failed")
        if record["tests"] < 1:
            raise ValueError("Incomplete test log")
        skipped = record.get("skipped", 0)
        if type(skipped) is not int or skipped < 0:
            raise ValueError("Invalid skip count")
        if skipped:
            # Skipped tests leave part of the capability unproven on this machine.
            return dict(row, status="incomplete", skipped=skipped,
                        next=f"{skipped} test(s) skipped. Install the missing local "
                             "dependency named in the log, then verify again")
        return dict(row, level="L3", status="tested", next="Review real production use")
    except (ValueError, OSError, TypeError, KeyError, RuntimeError):
        return dict(row, status="invalid-evidence")


def dashboard(root, skills):
    keys = set(SUITES).union(item["id"] for item in skills)
    return sorted((inspect(root, key) for key in keys), key=lambda r: (r["level"], r["id"]))
