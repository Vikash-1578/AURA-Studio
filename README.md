# AURA Studio • v0.1

## Line direction and writing

Run `produce` through `--until script` after fact checking. See the [writing workflow](SCRIPT_DESK.md#line-direction)
for automatic Hindi drafts, reviewed cuts, sound timing and visual requests.
Run `python aura.py verify screenwriting` for local checks.

For new factual work follow [Independent research](SCRIPT_DESK.md#independent-research).
Use `topic` to find leads, `investigate` to compare passages, and `new ... --independent`
to require a separate source review before scriptwriting. The Mercury example stops before writing.

## Agent coordination

Claude Code, Codex, Gemini or another operator can share **one local project directory**
through the CLI or MCP. Git copies do not share ignored project state. The planner assigns
the ten existing production roles. It does not start AI providers, schedule background work
or authenticate identities. Use unique worker IDs in a trusted workspace.

Try this offline with a new project ID. The example ends at research.

```sh
python aura.py new team01 veriova "The shadow that misses Earth"
python aura.py task team01 next claim --agent scout --rev 0
python aura.py task team01 research handoff --agent scout --ticket 1 --to editor --rev 1 --reason "Inspect source excerpts before writing the ledger"
python aura.py produce team01 examples/desk/brief.json --until research --agent editor --ticket 2
python aura.py plan team01
python aura.py task team01 next claim --agent reviewer --rev 3
```

- `next claim` chooses the first ready stage. Use a stage name to choose a specific ready task.
  Read the role, input evidence, deliverable, handoff note and downstream stages in the assignment.
  A named research finisher cannot claim factcheck under the same ID. Independent review
  still requires reading the sources and supplying a review file as described in SCRIPT_DESK.md.
- Each write advances the project revision. Use the latest `--rev` from `plan` for task changes.
  A ticket stays valid across sibling updates and changes on transfer. If a write conflicts,
  reload the plan before retrying. Never reuse a superseded ticket.
- For pipeline work use `produce ID SPEC --until STAGE --agent NAME --ticket N` with
  the assigned stage. It runs only that stage and checks ownership before saving.
  Voice and assets can run independently after storyboard. Scenes wait for both.
  Manual `task ... finish` requires nonempty project-relative evidence and is for manual workflows.
  Automatic production requires its own evidence manifests.
- For active tasks use `task ID STAGE ACTION --rev R --agent NAME --ticket N --reason "…"`.
  Use `handoff --to NEW` to pass progress, `release` to return work to the queue, or
  `block` to record a blocker. After a stopped worker, use `recover` with the replacement
  agent name and current ticket. No timeout silently transfers ownership. A transfer cannot
  kill a process already running. Keep drafts separate and inspect them before reuse.
- `resume` shows owners and `plan` includes current tickets. MCP exposes the same steps
  via `aura_plan` and writable `aura_task` (use `target` for the recipient).
  The standalone workflow remains available for unclaimed tasks. Verify with
  `python aura.py verify coordination`. No publishing or paid services are enabled.

Open the desktop console with `python aura.py desktop`. Use `python aura.py readiness` to see verification records for 19 departments. Status reflects the linked test suites. Use `python aura.py verify all` to refresh records on this computer.

For per-video click-through rate, average percentage viewed, revenue per thousand views and profit in INR, run `python aura.py economics examples/channel-results.csv`. The example uses fictional data. Replace it with one row per video over the same reporting period. Enter clicks from counted impressions and total watch minutes across views. Include all attributable costs for that period.

## Change one line without rebuilding the film

Edit the line in a copy of the brief, refresh its evidence with `gather` or a new `--review`, then run:

```sh
python aura.py revise OLD-ID NEW-ID edited-brief.json
```

The old project stays as it was. Voice takes, Blender plates and encoded scenes that did not change are reused, and the result lists which scenes are identical. The sound mix and final join are always rebuilt. New wording never skips the fact check.

Reuse also applies to `produce` and `render`. A scene is rebuilt when its content, an asset, a font, the drawing code or a tool version changes. A scene that wipes in from the previous one is rebuilt if the last frame of that scene changes. A sentence may also move the automatic visual choice of its neighbour.

Finished pieces are kept in .aura-local/cache, up to 8 GB, oldest removed first. `python aura.py cache` shows the size. Set AURA_CACHE=off for a clean render. The folder can be deleted at any time.

[Make paper collage films in thirty-eight styles without Blender](papercraft/README.md)

[Make black-and-white case-file films in twenty shots](casefile/README.md)

[Make moving-map films in thirty styles from real satellite pictures](mapfilm/README.md)

[Make business and money films in ninety-three shots](money/README.md)

[Render smoke, fire, water and cinematic lighting](PHYSICS.md)

[Compose full 3D scenes from script lines](SCENES.md)

[Design new objects and render procedural materials](DESIGNER.md)

[Create a 3D scene from a Hindi, Hinglish or English script](FACTORY.md)

[Render the Hindi GPU explainer with the 3D workbench](WORKBENCH.md)

[Start here for research, fact checking, line direction and two offline pilots](SCRIPT_DESK.md)

[External tool setup, tested examples and licence ledger](toolbridge/README.md)

[Production plan and next listening test](PRODUCTION_PLAN.md)
**Personal production workspace | Local CLI | ₹0 additional spend by default**

[Master Blueprint](MASTER_BLUEPRINT.md) · [Operator instructions](AGENTS.md) · [16 reference notes](references/index.md)

[Roadmap progress and evidence](PROGRESS.md) · [New-topic workflow and audit instructions](RECHECK.md)

## Topic research • review draft

```sh
python aura.py topic "Apollo 11" renders/notes --notes examples/apollo-notes.json
python aura.py topic "Apollo 11" renders/discovery --online --notes examples/apollo-notes.json
```

Use a fresh destination. The optional online mode sends only the public query to the NASA Image and Video Library, Wikipedia, OpenAlex and Crossref. Search results are unreviewed leads. Provider outages are recorded in ledger.json. No media is downloaded. Offline notes supply the excerpts, publisher labels, event phrases, expected year and proposed narration. The comparison checks phrase presence and four-digit years. It ignores identical excerpts and duplicate page URLs when counting publisher labels. Different labels do not prove source independence. The checker cannot interpret negation or verify that a sentence describes the right event.

Every claim needs at least two matching publisher labels and no conflicting years to create review-draft.json. The production command rejects a draft marked review_required. Check the original passages, date, publisher identity and narration before preparing a separate reviewed brief. Do not treat the discovery results or candidate status as release approval.

## Cinematic Documentary Engine • Veriova

The Apollo 11 example combines a graded crop and full archival photograph, an orthographic landing map and two original Blender reconstructions. The archive desk uses a volumetric spotlight and shallow depth of field. The lunar shot uses low-angle sunlight without fog. Its terrain and tread relief are illustrative. Both CGI shots are labeled. Sound cues are editorial effects.

Use the local Hindi Kokoro environment with requirements-lab.txt, FFmpeg, FFprobe and Blender with Cycles. The first command below explicitly downloads two public NASA images when missing. To work offline, supply the verified files in inbox/ first. Source records, credits and limitations are in [the source ledger](skills/documentary/references/sources.md). Image digests in documentary.py pin the expected originals.

```sh
python skills/documentary/scripts/assets.py
python aura.py new apollo-demo veriova "The experiment in a footprint"
python aura.py plan apollo-demo
python aura.py produce apollo-demo examples/footprint.json
python aura.py verify documentary
```

The output is a local Hindi review MP4 at 720 × 1280, 30 fps. Each CGI shot uses 72 rendered 432 × 768 frames interpolated to recorded speech timing. The asset stage saves the editable set.blend files. The scenes stage keeps the plate sequences, photos, sound cues, contact sheet and timeline together. Copy the whole scenes folder before re-editing. Use produce for this example since direct alone does not generate the required assets. Use a new project for a revised script.

The five presets are specific to this example. For another event, supply independently reviewed sources, a matching map and appropriate reconstructions. No autonomous historical research or scientific measurement is implied. Run the full preview separately from the fixture-based tests.

## Animation Engineering Lab • Tide

Use a Python environment with requirements-lab.txt, FFmpeg and FFprobe on PATH. The full run also needs Blender with Cycles. Tested locally with Blender 5.3 and OptiX. It builds a new scene in a background process, with CPU rendering available if no supported GPU is selected. Use a new folder for each run.

```sh
python aura.py animation-lab renders/tide
python aura.py animation-lab renders/tide-flat --flat
python aura.py render renders/tide/timeline.json renders/second-cut.mp4
python aura.py verify animation-lab
```

The full silent study runs 15 seconds at 24 fps in 720 × 1280. The flat version runs 12 seconds without Blender. Both include a layered coast, a masked word animation, an optical ripple and a small-angle pendulum wave. The full edition ends with an animated trefoil rendered using a custom Cycles node material. Keep the timeline beside forms/ for the full edit. Opening forms/Tide.blend lets you edit the geometry, keyframes and shader. Render the PNG sequence again after changing the Blender scene before exporting an updated MP4.

Inspect frames.jpg and benchmark.json. After each incoming transition, the decoder checks a minimum per-frame luma standard deviation of 12 and a mean absolute frame change of at least 0.08 on the 0–255 scale at 144 × 256. This catches blank or frozen shots. It cannot certify readability, realism or artistic quality. A failed numerical check leaves the output for inspection. See the [shot controls](skills/animation-lab/references/techniques.md) and [skill guide](skills/animation-lab/SKILL.md).

## Visual Intelligence Lab

Install requirements-lab.txt in the Python environment running AURA. Put an authorized clip in inbox/ and keep FFmpeg and FFprobe on PATH. Run with a new output directory.

```sh
python aura.py visual-lab clip.mp4 renders/study --seconds 30
python aura.py render renders/study/recipe.json renders/replay.mp4
python aura.py verify visual-lab
```

The lab inspects the first 30 seconds by default, up to 40 seconds or 1,200 decoded frames, whichever comes first. It uses encoded orientation, native presentation timestamps and a 224-pixel long edge. The default target favors active shots. Use --shot 2 to select the second detected shot. Open index.html locally with its adjacent files. Reference thumbnails stay in the report directory. Keep them private. The report.json file includes per-frame change and apparent motion, estimated cuts, a midpoint palette, possible text locations and audio onsets.

The lab renders two original silent orbit animations using the shot's dominant color, a possible heading position and duration bounded to 1.5–4 seconds. It remeasures both MP4s and saves the closer motion intensity as recipe.json. The recipe contains no source imagery or sound. This comparison does not measure artistic quality. See [the reusable skill](skills/visual-lab/SKILL.md) for interpretation and [local benchmark results](skills/visual-lab/benchmarks/local.json). The same four clips informed detector tuning. Accuracy on new footage is unknown.

## Creative Director • offline shot selection

Use one beat per line, a JSON array of beats, or a matching production brief. Give each run a fresh output directory.

```sh
python aura.py direct biz-blitz examples/biz-direction.txt renders/biz-plan
python aura.py direct-voice kokoro renders/biz-plan/voice.json renders/biz-takes
python aura.py direct biz-blitz examples/biz-direction.txt renders/biz-cut --takes renders/biz-takes
python aura.py render renders/biz-cut/timeline.json renders/biz-silent.mp4
python aura.py sound-design renders/biz-cut/sound.json renders/biz-takes renders/biz-mix
```

Open frames.jpg to compare early, middle and late frames for each shot. Read direction.json for the selected illustration, emotion, staging, camera, edits and unresolved review notes. The timeline is editable. Without takes, the duration is estimated. The standalone render is silent. Use produce below for an assembled MP4 with evidence checkpoints.

In a production brief, omit a beat's visual to enable automatic selection. Explicit visual choices are retained. Added visual names include tag, receipt, parcel, coin, fork, clock, echo and lens. The planner uses Hindi and English patterns, including a solar eclipse sequence and business terms. It assigns opening curiosity, contrast and resolution by position and wording. Direct and produce stop for unresolved generic inserts. Use gather with a local library or selected Commons media. Check that metaphors fit the narration.

The planner varies consecutive automatic motifs and inserts camera holds after two moving shots. It preserves repeated manual choices with a review note. Three sampled frames per shot are checked for low grayscale contrast and little visual change. These are prompts for human review. They cannot assess taste, factual accuracy or every frame. In produce, inspect board.json in the storyboard stage and frames.jpg and visual-review.json in scenes. Existing completed projects keep their cached direction unless reopened.

## Master Orchestrator • local preview

Start with a reviewed JSON brief. Match its channel and brief exactly when creating the project. Use the Python environment with the render and voice dependencies, cached Kokoro Hindi model, FFmpeg and FFprobe.

```sh
python aura.py new eclipse-demo veriova "Why not every new moon?"
python aura.py plan eclipse-demo
python aura.py produce eclipse-demo examples/eclipse.json --until voice
python aura.py resume eclipse-demo
python aura.py produce eclipse-demo examples/eclipse.json
```

Omit the stop point for a single run. The ten planner stages save a source ledger, check evidence, prepare narration and direction, plan shots, generate voice takes, register procedural art, render against recorded durations, mix effects and speech, mux a portrait MP4 and check timing, dimensions, loudness and peak. Directed projects mix the combined directed recording and prefer its processed version when available. The CLI prints the local preview path. Review the video and rights before use. No upload or publication occurs.

The example draws on NASA's [eclipse FAQ](https://science.nasa.gov/eclipses/faq/) and [eclipse geometry](https://science.nasa.gov/eclipses/geometry/). Diagrams exaggerate angles and distances. Operators provide reviewed lines and source links. The original offline example texts and source URLs are fingerprinted. For changed scripts and new subjects, run gather before produce. See [the evidence and media guide](RECHECK.md). Choose a visual from eclipse, new-moon, tilt, miss, aligned or the keys in studies.NAMES. Use kokoro or voxcpm2 with its own local dependencies. Only Kokoro has been exercised end to end on this example.

Retry the same command after fixing a failure. Completed stages are reused after checking the brief and artifact hashes. New attempts preserve earlier folders. Keep notes outside stage folders. If evidence changes, inspect the plan and reopen the affected task using its current revision. For a changed brief or an unrelated manual project, use a fresh ID. Code or model changes alone do not invalidate cached work. Automated tests use stand-ins for the full ten-stage handoff and exercise the real planning and diagram code separately.

## Start here

Folder ko apne AI assistant mein kholo. Use bolo **“AGENTS.md padho, doctor chalao, aur active projects dikhao. Agar koi project nahi hai toh mere brief ka wait karo.”** A file-capable client needs local command access. No API keys, account connections or package installs are required by this CLI.

Use Python 3.10+ on a local filesystem (Windows rename or POSIX hard links). Use python3 where appropriate. Run from this folder. FFmpeg and FFprobe are optional for a temporary one-second media test.

~~~sh
python aura.py doctor
python aura.py list
python test_aura.py
~~~

## Example handoff

These commands create a REAL local example project. Use a fresh ID for each new production.

~~~sh
python aura.py new surat-01 biz-blitz "Surat diamond trade, 60 seconds, Hinglish"
python aura.py resume surat-01
python aura.py save surat-01 --rev 0 --done "Brief captured" --next "Verify trade figures and year" --decision "Use a product close-up"
python aura.py resume surat-01
~~~

A new assistant can read current.next, current.revision, the channel profile and three recent entries. Pass the current revision on every save. Optional fields include --evidence and --blocker. Entries are owner or agent reports, never automatic proof. Older entries remain under projects/ID.aura/checkpoints/. If a save conflicts, resume and reconcile first. Preserve the full project folder when changing machines. Copy private footage separately with permission. Back up projects before migration. Avoid simultaneous writers and cloud-synced active folders.

## Release boundary

Working now — environment inventory, optional local encode/decode smoke test, project creation, two channel profiles, save/list/resume across processes, stale-write rejection and common AI instructions. The doctor checks command discovery. Only FFmpeg and FFprobe receive a functional probe. Hardware inventory and optional encoding benchmarks are described below.

Planned — automatic installers, full hardware benchmarks, model routing, visual dashboard, content generation, automated media learning, speech analysis, editor, publishing and desktop application. The roadmap lives in the blueprint. The optional local MCP bridge is tested with the official Python client. Individual AI applications and end-to-end production remain unverified. The starter includes no downloaded reels or private projects.


## Cinematic sequences

One renderer serves every subject. A sequence is a scene description: shots with layers,
a depth for each layer, a framing and a camera move. `cinema.py` turns that into the
timeline `production.py` already renders, so a new film is configuration and assets, not
a new renderer. The defaults are explained in [the production notes](references/cinematography.md).

```sh
python -m unittest test_cinema -v
python aura.py verify cinema
python aura.py render renders/dyatlov-final/timeline.json renders/dyatlov-final/sequence.mp4
```

- Camera moves: push-in, pull-back, track-left, track-right, crane-down, crane-up, drift
  and hold, at gentle, normal or strong travel. Every move holds still at both ends.
- A move over a single depth plane is refused, because without separated layers a push
  is only a scale. Give `flat_reason` to allow it deliberately.
- A shot that repeats the framing and move of the shot before it is refused. Give
  `repeat_reason` for a deliberate matched pair.
- `plate` plays a rendered PNG sequence, so a Blender set is rendered once and the cut,
  type and grade can change without re-rendering. `fill` covers the frame whatever
  resolution the plate was rendered at.
- `map` draws real coordinates: local equirectangular projection, great-circle scale bar,
  a route that reveals by length, and the note it carries is drawn on the map.
- `scrim` is a soft dark band that keeps type readable over bright picture.

Two worked examples share all of this code and differ only in their description:
[examples/dyatlov-concept-b.json](examples/dyatlov-concept-b.json) with a Blender plate,
and [examples/roopkund-sequence.json](examples/roopkund-sequence.json) with procedural
layers. The Blender set is the only topic-specific code; a subject without one uses the
procedural layers.

## Production engines

Each shot goes to the engine that suits it. All three deliver plates, so one timeline
composes them under one camera with one set of evidence checks.

| Engine | Used for | Measured here |
|---|---|---|
| Blender Cycles (`set3d.py`) | 3D sets, terrain, volumetric light | 36-frame 216x384 draft in 9.6 s on an RTX 5050 |
| HyperFrames (`hyperframes_plate.py`) | documentary graphics, typography, maps, overlays | 120-frame 720x1280 graphic in 9.8 s render, 16.2 s to a cached plate |
| Pillow compositor (`production.py`) | the master timeline: camera parallax, plates, grain, transitions | same map shot composed in 4.8 s |

HyperFrames is an HTML, CSS and GSAP framework with a local CLI that renders through
headless Chrome and FFmpeg on this machine. It is the stronger engine for type and
graphics: its own gate checks lint, runtime, layout, platform safe areas, contrast,
craft and motion, and it caught both a sub-pixel letter-spacing animation and text
outside the TikTok and Reels safe areas in the first draft of the Dyatlov map. The
bridge runs that gate, refuses to continue on an error, renders, splits the result into
a plate folder and caches it against the project's own files.

```sh
python -c "import set3d; print(set3d.build('examples/sets/night-slope.json','renders/slope',draft=True))"
python -c "import hyperframes_plate as hf; print(hf.plate('renders/hf-eval','renders/dyatlov-final/mapgraphic'))"
```

A 3D set is a description, not a script: terrain, a ridge, objects from a shape library
(a-frame, mound, pole, block), lights and a camera move, all as JSON. The Dyatlov slope
lives in [examples/sets/night-slope.json](examples/sets/night-slope.json) and a second
set, [lake-shore.json](examples/sets/lake-shore.json), is the same builder with different
data. Rebuilt from configuration, the slope matches the earlier hard-coded script to a
mean difference of 0.26 of 255.

## Creative inspection

`inspection.review(timeline, folder)` composes sample frames and reports per shot: motion,
speed changes across a move, structural against pixel change, contrast, depth planes and
which camera channels move. It then checks repeated compositions by thumbnail hash,
repeated layer templates, continuity at cuts, visual hierarchy, type size and type
contrast against the picture actually behind the words, and narration timing against the
measured mix.

Every check records its method. **measured** is arithmetic on the composed frames or on
recorded times. **heuristic** is a rule that is often right. **human** is a judgement no
measurement replaces, and those rows stay pending: whether a picture earns its line,
whether a reconstruction is responsible, and whether the sequence is any good. A report
with no review flags has not been judged, only measured. A declared hold is reported as
noted rather than as an accidental still, so intentional stillness is not punished.

## Skill discovery

Run `python aura.py skills` to list local packages or `python aura.py skills "resume"` to find the handoff guide. Search matches every query word across the ID and description, ignoring case. Each skills/ID folder needs skill.json with id and description, plus SKILL.md. Discovery never executes skills. The first guide uses the core CLI and its tests. Training packages add practice scenes, benchmarks and review notes.

Run all tests with `python -m unittest discover -v`.
## Local memory

Resume returns five independent memory scopes. Each shows up to five newest active keys, total matches and a revision. Search older keys with --query. Search matches every word across key and note, ignoring case. It leaves project history unchanged.

| Scope | Visible to | Example |
|---|---|---|
| project | One project | Shorten shot 4 |
| channel | Projects of the same channel | Approved recurring type style |
| core | All projects | Studio workflow conventions |
| personal | All projects | Owner-approved global preferences |
| experience | All projects | Reusable technical lessons without private details |

Example for the surat-01 project above with an empty project memory. Replace the example note and source with real observations.

~~~sh
python aura.py resume surat-01
python aura.py remember surat-01 project opening --rev 0 --note "Test the ship close-up" --source "Storyboard draft 1"
python aura.py resume surat-01 --query ship
python aura.py remember surat-01 project opening --rev 1 --retire --source "Draft superseded"
~~~

Use memory.project.revision for this example, independent of current.revision. Reuse a key with a new note to replace its active value. Retirement hides a key while preserving history. Concurrent saves at an old revision fail. Notes are limited to 600 characters and sources to 200. Keep secrets out. Memory cannot change permissions, spending or publishing controls.

Project notes travel with the project folder. Other scopes live in .aura-local/ at the repository root. Both locations are plaintext and Git-ignored. A fresh clone starts without them. Transfer both privately for continuity on a new computer. Anyone with local filesystem access can read them. Scopes filter retrieval and do not enforce access control.

## Production planner

Run `python aura.py plan ID` on any project. This offline planner includes the project brief and channel in a fixed workflow. It proposes the next ready task and lists prerequisites, assigned roles and blockers. The operator or a connected assistant performs the creative work. No model, renderer or publisher runs automatically.

Research → factcheck → script → storyboard. Storyboard unlocks voice and assets. Assets and voice unlock scenes → mix → edit → QA → owner review. Roles can work independently, but saves must be serialised.

Example for a new project at revision 0. Before finishing research, create and check a real sources.md inside projects/pilot.aura/. Substitute the latest project revision if other checkpoints exist.

~~~sh
python aura.py new pilot veriova "How night trains work"
python aura.py plan pilot
python aura.py task pilot research block --rev 0 --reason "Waiting for archival data"
python aura.py task pilot research unblock --rev 1 --reason "Archive received"
python aura.py task pilot research finish --rev 2 --evidence sources.md
python aura.py resume pilot
python aura.py task pilot research reopen --rev 3 --reason "Source corrected"
~~~

Each task update appends a project checkpoint. Freeform save records notes without completing a task. After the first workflow event, list and resume derive next actions from dependencies. Use plan for full details. Memory revisions remain independent.

Finish records a SHA-256 digest of one nonempty project-relative file. Check the actual content yourself. The digest only checks that file, not references inside it, factual accuracy or owner approval. Reading an active plan rechecks evidence, which may take time for large files. Missing or changed evidence becomes stale. Restore the original or reopen the task to invalidate downstream progress. Independent branches and old files remain. Block, unblock and reopen require a reason. QA completion stops at review, even if a report claims approval.

## Capability dashboard

- `python aura.py capabilities` inspects local reports, weakest levels first. It does not run tests.
- `python aura.py verify memory` checks one registered capability.
- `python aura.py verify all` runs all registered suites. Use `python -m unittest discover -v` for the complete regression suite including registry tests.

The built-in mappings cover project handoff, memory, production planning, skill discovery, offline learning, local video analysis, portrait rendering, motion graphics, product CGI, WAV export and hardware checks. Each mapping in capabilities.py lists a reviewed test module and inputs. Review the code first in an unfamiliar checkout. New skill manifests cannot register commands. Extend the mapping when dependencies change.

A discovered skill without a mapping or a missing required input gets L0. A mapped implementation with inputs gets L2. Only a positive test count, a successful run and matching inputs get L3. A suite that passes but skips a test is reported as incomplete with the skip count and stays at L2, because the skipped part is unproven on this machine. Install the dependency the log names, then verify again. The registry does not automatically award L1 research credit, L4 production readiness or L5 benchmark status.

Each local .aura-local/checks/ID.json contains the latest run, UTC time, suite, test output, platform, Python version and input hashes. Rerunning replaces the previous report. Changed tracked inputs or runtime invalidate a pass. These local reports are editable and do not prove authorship. Keep them out of Git and rerun verification on a fresh clone. The dashboard measures the declared inputs only.

## Hardware and portrait encoding

`python aura.py doctor` also reports a readiness block: which local packages are importable (NumPy, Pillow, OpenCV, ONNX Runtime, PyTorch, kokoro-onnx, voxcpm, mcp) and whether the Kokoro model files and the VoxCPM2 snapshot are present, with the folders it checked. It reads the filesystem and import metadata only; it never loads a model.

Run `python aura.py hardware` for a local snapshot. Windows reports CPU name, logical threads, usable and available physical RAM, and display adapters. Linux memory uses /proc/meminfo when present. NVIDIA memory uses nvidia-smi where available. Missing readings remain null or empty. Display enumeration can include integrated GPUs with no dedicated VRAM measurement.

Run `python aura.py hardware --benchmark` to compare FFmpeg libx264 (veryfast) and NVIDIA h264_nvenc (p4) using three synthetic 90-frame portrait clips per available encoder. Each clip targets 1080×1920, 30 fps, H.264 at 8 Mbps. Results include process startup and generation time. FFprobe separately counts decoded frames and checks dimensions and codec. Temporary clips are removed after measurement.

The fastest passing median suggests an encoder. For a simple preview, the initial heuristic requests 1080×1920 with at least 8192 MiB of available RAM and 30 measured fps. Otherwise it suggests a 540×960 proxy. Rerun when system load changes. This does not measure Blender rendering, AI inference or image quality. It never changes final export settings. The hardware verification suite uses fixtures, so run the benchmark separately on each machine.

## Optional local MCP server

The CLI remains standard-library only. For the bridge, install the [official Python SDK](https://github.com/modelcontextprotocol/python-sdk) in a separate environment. The pinned 1.30.0 and the current 2.x line both work: the bridge imports FastMCP on 1.x and the renamed MCPServer on 2.x, and the transport suite passes on both. Verified on Windows with Python 3.11 against mcp 1.30.0 and mcp 2.4.1.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-mcp.txt
.\.venv\Scripts\python.exe -m unittest test_mcp -v
~~~

Configure a trusted client's stdio launcher with absolute paths. This example uses JSON for clients that accept mcpServers. Replace both paths for your checkout. On Linux or macOS use .venv/bin/python.

~~~json
{
  "mcpServers": {
    "aura": {
      "command": "C:/path/to/AURA-Studio/.venv/Scripts/python.exe",
      "args": ["C:/path/to/AURA-Studio/aura_mcp.py"]
    }
  }
}
~~~

The client starts the server as a child process. No network listener, credentials or global config changes are required. Tool responses can reach the client provider. Connect only an authorised client. Read access includes all local project summaries and relevant memory. Never store secrets in notes.

| Default tools | Purpose |
|---|---|
| aura_list_projects, aura_resume_project | Inspect local work and handoff context |
| aura_plan | Read the project dependency graph and evidence status |
| aura_skills, aura_capabilities | Discover skills and inspect existing results |
| aura_learn | Search reference cards only. Local inbox excluded |
| aura_hardware | Read local inventory without benchmarking |

Append "--allow-writes" as a separate second argument after the script path to additionally expose aura_create_project, aura_checkpoint, aura_task and aura_save_memory. No arbitrary shell, installation, publishing or paid operations are exposed. Use current.revision for checkpoints and tasks, and memory[scope].revision for notes. After a conflict or lost response, resume before retrying.

Run the full suite using the environment interpreter. Without the SDK, unittest skips the optional transport module. The 31 core capability checks are separate. The transport tests start disposable server processes, verify both permission modes, reject invalid writes and compare a second session with CLI state. No live user project is modified.

## Offline learning cards

~~~sh
python aura.py learn --limit 16
python aura.py learn --channel veriova
python aura.py learn "surat diamond"
python aura.py learn --channel shared --limit 5
~~~

Every search rebuilds the index in memory from references/index.md plus top-level UTF-8 .txt and .md files in inbox/ except README.md. Use one note or one URL per line. In links.txt use URLs only. No recursive scans. Blank lines and headings starting with # are skipped. Files over 1 MiB, invalid UTF-8, redirects and binary files with NUL bytes produce warnings. Keep secrets, signed URLs and private account links out of notes. CLI results can contain private text. MCP aura_learn reads only the reference index.

All words must match across the URL, ID, channel, tags and notes. Results default to 10 cards, maximum 50. Each card previews up to three notes of 600 characters each and ten source locations. Whitespace-normalised identical notes merge. Instagram reel variants and tracking links merge by canonical URL. Removed notes disappear on the next search. The shared filter selects general leads only.

The first 16 sources have curated practice prompts and acceptance checks. New items get a general exercise. Tags use keyword matching. All cards are unverified. No network requests, media analysis, execution, model training or automatic promotion occur. Inspect the original evidence and run the exercise before incorporating a technique.

## Local video analysis

Place an authorised clip directly in inbox/. With FFmpeg and FFprobe on PATH run the following from this folder.

~~~sh
python aura.py analyze-video "reference.mp4" --seconds 30 --extract
~~~

Accepted local filenames include MP4, MOV, MKV and WebM. No URLs, subfolders or network downloads. This command is CLI-only. The default window is the first 60 seconds, adjustable from 1 to 120 seconds. Without --extract the JSON goes to stdout. With --extract a new Git-ignored .aura-local/analysis/clip-*/ folder contains report.json, timeline.html and JPEG previews for up to 12 scenes. Open timeline.html locally and keep its images alongside it.

The first video track is sampled at 8 fps on a 64×36 grid. The adaptive default combines strong 18% changes with isolated peaks of at least 5.5% and three times the local median. The old 23% setting remains an experiment baseline. Inside each segment, average frame change excludes the opening cut. A single sample gives no motion estimate. Colours are the four most common quantised RGB groups at the representative sample. Percentages cover only these groups. Audio RMS and peak are measured from the first audio track downmixed to 8 kHz mono. No samples, digital silence and audible signal have separate representations.

Review the source before making edit decisions. Sampling can miss fast cuts, fades and similar colours. Flashes or camera movement can cause false positives. Pixel change does not identify objects or easing curves. Audio measurements are not speech recognition or a loudness compliance check. The module does not download, train on or publish footage. Local clips and analysis exports remain private to this checkout.

## Render a vertical film

The experimental local compositor takes an editable JSON timeline. The original [Night Mail demo](examples/night-mail.json) uses three shots, procedural illustrations and synthesised railway effects. No downloaded media, hosted models or API keys. Install Pillow in the same interpreter. FFmpeg needs libx264 and AAC. Use FFprobe for frame checks.

~~~sh
python -m pip install -r requirements-render.txt
python aura.py render examples/night-mail.json still.png --frame 65
python aura.py render examples/night-mail.json night-mail.mp4
~~~

Use a new output filename each time. Keep generated files under a local project or outside the checkout. The demo is 720×1280 at 30 fps for 360 frames. Time is zero-based. Scenes play sequentially, with local layer start inclusive and end exclusive. Later layers paint on top. Change a text layer or edit the camera tracks in the example. Use a layer like {"kind":"image","file":"photo.png","x":360,"y":640,"scale":0.5} with an authorised image beside the timeline. Coordinates specify layer centre. A number holds still. Ordered [frame,value] pairs interpolate between keys. Set ease to true for smooth position changes. Camera zoom and translation scale with depth. Text defaults to depth zero. Snow is a screen-space effect. Remove the top-level foley field for silent export.

Use trusted timelines and images. Artwork layers are specific to this example. Text uses locally available Impact, Georgia Italic and Consolas Bold with fallbacks. Appearance can vary across machines. Inspect your own titles for fit. The engine does not yet assemble narration, video layers or arbitrary audio clips. Pillow is optional for other CLI operations. Without it production checks cannot earn L3.

## Paper motion graphics

Render [Moon Phases](examples/moon-phases.json) with the same Pillow and FFmpeg setup.

~~~sh
python aura.py render examples/moon-phases.json moon.mp4
python aura.py render examples/moon-phases.json transition.png --frame 128
~~~

The editable 405-frame example uses three scenes. All positions use the 720×1280 canvas. Scenes can set grain (0–48) and tear_in (a frame count shorter than the scene). The tear overlays the incoming shot on a hold of the previous final frame, so it adds no runtime. The incoming local clock starts immediately.

Text, images and art support mask (wipe, circle or tear), eased reveal from 0 to 1, rotate in degrees and a shadow flag. Text tracking accepts pixel keyframes. Apply these before placing the layer. Snow remains a full-frame overlay. The paper sound cue timings are specific to this demo and must be adjusted in lunar_art.py if the edit changes.

The Moon layer takes phase as the illuminated fraction of the visible disk, with the lit side drawn on the right. This is an illustrative waxing view. The artwork, textures, diagram and synthetic paper effects were generated locally. The opening reverses the reveal for the question. Orientation, timing, terrain, sizes and distances are illustrative. For the underlying geometry see [NASA’s Moon phases explanation](https://science.nasa.gov/moon/moon-phases/).

## Blender product studio

[ZEST](examples/zest.json) is a fictional sparkling drink concept for Biz Blitz. The scene generator builds a cylindrical aluminium can, packed wrap, pull tab, condensation, curved backdrop, podium, animated camera and area lights. The post-production pass adds animated titles and synthetic fizz, impact and movement sounds. It uses no stock media or music.

Use Python with requirements-render.txt installed, Blender (tested with 5.3), FFmpeg and FFprobe on PATH. Run from a trusted checkout. Blender starts with factory settings in a separate background process. Never paste the scene script into an open editing session.

~~~sh
python aura.py product examples/zest.json renders/zest-preview --preview
python aura.py product examples/zest.json renders/zest-full
~~~

Preview produces one 360×640 still per shot, a packed product.blend and a log. The full command retains the Blender file, separate PNG frames and finished reel.mp4. Budget disk space for all intermediates. The scene probes supported Cycles devices. Use --cpu with a new directory if the available GPU fails. Machine-specific output and job details under renders/ are Git-ignored.

The brand, flavour, volume and hex colours control the label. Set headline for custom final text. Keep titles short and inspect fit. Width determines a 9:16 frame. Shots are contiguous, one-based, inclusive [start, end, firstPose, lastPose]. Each pose is [camera azimuth in degrees, horizontal distance, height, target height, can tilt in degrees, can turn in degrees]. Blender interpolates the poses. The default sequence has lid detail, label tracking and a hero shot.

To resume an interrupted render, repeat the same command in the same environment. The renderer checks job inputs, label digest and PNG integrity and dimensions. Never run two writers in one directory. Use a new directory after changing the recipe or generator. Do not mix edited frames with generated ones. An existing reel is preserved. The saved .blend represents the raw CGI pass. Typography overlays and audio are applied separately by product_finish.py. Modifying the saved .blend does not change the CLI generator. Render manual edits from Blender separately.

The product-3d test suite covers input checks, label consistency, restart detection, sound timing and a short encode. Test an actual Blender installation separately with --preview. A successful unit suite alone does not verify GPU support.

## Local narration

Use the Python environment with the speech packages installed. Both adapters produce new mono 16-bit WAV files and reject silent, nonfinite or very short signals. Peak is normalised to 85% of full scale.

~~~powershell
python aura.py voice voxcpm2 "हर रात चाँद का आकार अलग क्यों दिखता है?" take-vox.wav --style "Warm male Hindi documentary narrator, clear and curious"
python aura.py voice kokoro "हर रात चाँद का आकार अलग क्यों दिखता है?" take-kokoro.wav --language hi --speaker hm_psi
~~~

Use up to 300 characters per take. Kokoro defaults to Hindi hm_psi or am_michael with --language en-us. For VoxCPM2 the text controls language. A voice design description is optional. No reference recording is needed. Voice synthesis is CLI-only.

On a new machine, install a suitable PyTorch build and requirements-voice.txt in a dedicated environment. The tested host used Python 3.11 and CUDA PyTorch 2.11. Provision weights separately.

- [OpenBMB VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) uses the existing Hugging Face cache or AURA_VOXCPM_DIR pointing to a complete local snapshot. The adapter disables denoiser loading and compilation.
- [Kokoro ONNX v1.0 release](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) supplies kokoro-v1.0.int8.onnx and voices-v1.0.bin. Place the two files in .aura-local/models/kokoro/ or set AURA_KOKORO_DIR to their folder.

The voice-export checks use NumPy fixtures and mocked synthesis. They verify output mechanics only. Test each installed model separately with an actual line and review pronunciation by ear before publication. Keep private scripts and weights outside tracked paths.

### Offline narration mastering

Use NumPy and FFmpeg with a 1–120 second mono PCM16 WAV at 16–48 kHz.

```sh
python aura.py master-voice take-vox.wav renders/voice-01 --preset veriova
python aura.py master-voice take-kokoro.wav renders/voice-02 --preset biz-blitz --keep-pauses
```

Choose a new output folder. The source stays intact. The CLI applies a high-pass filter, EQ based on spectral balance, compression and oversampled peak limiting. It checks processed.wav against −18 LUFS (±0.5 LU) and a −2 dBTP ceiling. These targets apply to isolated narration. Check the final mix separately.

Veriova shortens internal quiet gaps longer than 630 ms to 550 ms. Biz Blitz uses 480 ms and 400 ms respectively. Detection uses a −40 dB threshold, so use --keep-pauses for quiet delivery, dramatic pauses or synced narration.

In comparison.wav the original plays first, followed by 800 ms of silence and the master. Both sections are gain-matched within 0.2 LU. See report.json for measured levels, timing and EQ. Listen for clipped words, harsh consonants and natural pacing before release.

### Direct Hindi narration

```sh
python aura.py direct-voice kokoro examples/direction.json renders/moon-k --channel veriova
python aura.py direct-voice voxcpm2 examples/direction.json renders/moon-v --channel biz-blitz
python aura.py direct-voice kokoro examples/direction.json renders/moon-dry --dry
```

Use 1–30 cues, up to 300 characters each and 120 seconds total. Each cue needs text, delivery (neutral, curious, suspense or reveal) and pause_ms (0–5000). Both engines use FFmpeg tempo changes and relative line levels. VoxCPM2 also receives a style prompt. Separately generated takes can vary in speaker identity. Review by ear for consistency, pronunciation and intended emotion.

Keep the original line WAVs. The joined directed.wav has a timeline.json with zero-based sample ranges (end excluded). Pauses add digital silence between padded takes. Use master-voice with --keep-pauses to preserve timing.

### Channel voice profiles

Each channel file carries a voice block: a Kokoro speaker, a VoxCPM2 style prompt, level matching and the processing preset. `--channel` loads it, `--speaker` and `--style` override one field, and `--dry` turns the processing off. A profile key that does not apply to the chosen engine is dropped, so Kokoro never receives a style prompt and VoxCPM2 never receives a speaker name. A production brief may carry its own voice block, which overrides the channel for that film.

| Channel | speaker (Kokoro) | style (VoxCPM2) | level | process |
|---|---|---|---|---|
| veriova | hm_psi | Warm male Hindi documentary narrator | true | veriova |
| biz-blitz | hm_omega | Energetic male Hindi business presenter | true | biz-blitz |

With level matching on, every cue is moved to one spoken level, by at most 12 dB, before its delivery gain. Separately generated takes drift in loudness and the match removes that drift, so the only level differences left are the ones the direction asked for. Each cue records its own level_db.

With a processing preset, direction writes a second file beside the dry take: directed-processed.wav, the same length and sample rate, carrying the channel high-pass, EQ and compression. The delivery emphasis is applied after that chain, so the compressor cannot flatten it. The dry directed.wav is never overwritten. The score records which file the mix must use, and report.json names it in dialogue_source. Measured on the eclipse brief: the four neutral lines went from a 1.67 dB spread to 0.36 dB, and the reveal line moved from 1.21 dB below the opening line to 0.88 dB above it, against an intended +1.2 dB.

### Pronunciation dictionary

A production brief may carry a pronunciations object mapping a written form to the spoken form. The storyboard stage rewrites the narration cues before synthesis, so the respelling reaches both the voice engine and the stored cue text, and the scenes stage keeps planning against the same words. Entries are applied longest first, on whole words when the entry starts and ends with a letter or digit, and are case sensitive. Use at most 200 entries, each 1-60 characters mapped to at most 120.

```json
{"pronunciations": {"AI": "ए आई", "API": "ए पी आई"}}
```

Use it for English abbreviations inside Hindi narration, product names and numbers the engine reads wrongly. It changes the spoken text only. It does not change the beat text in the brief, the sources or the evidence binding, so run gather again only when the narration itself changes.

### Review Hindi takes offline

Install faster-whisper (tested with 1.2.1) and provision its small model in the local cache. Use a trusted direct-voice output folder containing timeline.json and the original numbered line WAVs. The command never follows filenames from the timeline. It rebuilds the mix from individual lines, so edits made to a combined WAV are excluded.

```sh
python aura.py voice-qa renders/moon-k renders/moon-k-check
python aura.py voice-qa renders/moon-v renders/moon-v-check --retries 1
```

Read quality.json before using directed.wav. Attempt zero is the source folder take. Later attempts are numbered WAVs in the new folder. The selected index is zero-based. Word times are estimates in each raw take. The new timeline describes the joined audio. The original folder stays intact.

- Matched means normalized ASR text agrees with the script and no acoustic warning fired. Check pronunciation and emotion by ear.
- Review includes small wording or spelling differences, internal quiet gaps of 800 ms or longer and median pitch shifts over 0.4 octaves relative to the first usable pitch. This pitch estimate can reflect emotion, noise or tracking error. It cannot identify a speaker.
- Unresolved means a large text mismatch remains. Hold the output for correction. Successful export alone does not clear any take for publication.

Retries default to zero. Set 1–3 per cue to regenerate after large word count differences, empty transcripts, character similarity below 50% or long internal silence. Selection prefers candidates without large mismatches, then fewer long gaps, stable pitch and higher text similarity. Identical retries are possible. Tests use simulated recognition and synthesis. Real output requires listening review.

Optional --trim-tail tries a separate copy if all candidates have major mismatches. It requires an apparent matching prefix of at least four words, three or more extra tokens and a nearby quiet gap of at least 350 ms. It rechecks the shortened audio and always marks a selected trim for listening review. A cut can lose speech if word timing is inaccurate. Compare the ending with the original.

### Cinematic sound design

Use NumPy and FFmpeg. Preview the supplied 13.5 second example with a local Kokoro installation. The optional --bed argument takes a local ambience or licensed music WAV covering the whole timeline. Omit it for narration and procedural effects alone.

```sh
python aura.py direct-voice kokoro examples/moon-hindi.json renders/moon-voice
python aura.py sound-design examples/moon-sound.json renders/moon-voice renders/moon-mix
ffmpeg -n -i moon.mp4 -i renders/moon-mix/master.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -movflags +faststart moon-mixed.mp4
```

Match the video duration to the score before muxing. When the score carries a directed block, the mix places the joined directed.wav once at its recorded offset, so the tempo, relative line levels and pauses chosen in direct-voice are the ones heard in the master. Every line factor must then be 1, a factor other than 1 is rejected as double processing, and report.json records dialogue_source. A directed.wav beside the takes is never silently replaced by the flat raw lines. Without a directed block the mix falls back to the numbered line WAVs in order, where lines are [start seconds, tempo factor] and override the original direction timing. A factor above 1 speeds up a line. Effects are [kind, start seconds, duration seconds, peak dBFS, start pan, end pan]. Choose impact, paper, sweep or riser. Pan ranges from −1 (left) to +1 (right). Quiet windows [start, duration] fade effects and background to silence while keeping speech. Use 1–60 seconds per mix.

Outputs include three stereo stems, a 48 kHz master and report.json with line times, ducking depth, loudness and true peak. Narration reduces the background by up to 9 dB and effects by up to 4.5 dB. The master targets −16 LUFS ±0.5 and a ceiling of −1.5 dBTP. Review the encoded result by ear and check transcription before publishing. Source audio, generated ambience and demo renders stay local.

### Creative Director

Generate an offline shot plan for a short script. Each nonempty line is one shot. Single paragraphs split on common sentence endings. A direct-voice JSON array also works as a source of text. Existing delivery and timing fields are replanned. Use 1–30 beats, up to 300 characters per beat and 60 seconds overall.

```sh
python aura.py storyboard biz-blitz examples/margin.txt renders/margin
python aura.py storyboard veriova examples/moon-hindi.json renders/draft
python aura.py direct-voice kokoro renders/draft/voice.json renders/takes
python aura.py storyboard veriova examples/moon-hindi.json renders/measured --takes renders/takes
python aura.py sound-design renders/measured/sound.json renders/takes renders/mix
```

Read storyboard.html offline. The file plan.json stores the screenplay, shot list, camera and art notes, asset requests, review flags and production dependencies. Frame ranges use 30 fps with exclusive ends. Estimated timings use word counts. Recorded timing checks the supplied script against timeline.json and measures each numbered raw WAV. Use the resulting sound.json with those same takes. The joined direct-voice mix has its own timing. Recheck sync after editing. The storyboard does not conform an existing video.

For an active project, use a new folder inside its project directory. When the storyboard task is ready and reviewed, use the project-relative plan.json as its evidence. Planning alone never changes project status or approves a claim.

This version uses Hindi and English keyword rules, channel profiles and schematic drawings. Subjects outside the library get generic framing suggestions. Review subject selection, factual accuracy and rights before production. The margin example uses fictional amounts and excludes other expenses.

### Motion Atlas

The nine 30 fps portrait studies run three seconds each. The visual render is silent. The optional local effects mix uses NumPy and FFmpeg. Run from the repository root with new output names.

```sh
python aura.py render examples/motion-atlas.json atlas.mp4
python aura.py sound-design examples/atlas-sound.json . atlas-mix
ffmpeg -n -i atlas.mp4 -i atlas-mix/master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -movflags +faststart atlas-final.mp4
```

To render one study, keep only its scene in a copy of the visual timeline. The 27-second sound file belongs to the complete reel. Use render with --frame 403 for a still of the tracking shot.

Ordinary timelines can use the same controls without the study labels.

- Set camera ease or layer ease (position) and scale_ease to linear, smooth, quint, expo-out or spring. Use spring only where overshoot is safe. Existing boolean easing still works.
- Set shot shutter to 0.75 for eight temporal samples across three quarters of a frame. Samples stay inside the shot. The split-screen study uses sixteen samples. More samples increase render time.
- Use mask blinds with keyframed reveal for a staggered wipe. Use depth on layers to vary camera response.
- Layer kind kinetic takes a short Latin text label, size and color. Layer kind particles accepts seed, count (1–2000) and color. Use start and end to time each burst. Both layers render in a 720 × 1280 local canvas.

```json
{"schema":1,"fps":30,"scenes":[{"id":"launch","frames":72,"layers":[
  {"kind":"particles","seed":7,"count":620,"color":"#ff9150"},
  {"kind":"kinetic","text":"AURA","size":164,"color":"#ffecca"}
]}]}
```

### Biz Blitz editorial graphics

The 32-second fictional ZEST study connects nine shots with one editable story in examples/can-story.json. Its unit selling price and two costs are integer INR. Figures and history are invented for teaching. The remainder excludes any unlisted expenses. Bars start at zero. The ring uses each amount divided by the sale price.

```sh
python aura.py render examples/can-story.json can.mp4
python aura.py sound-design examples/can-sound.json . can-mix
ffmpeg -n -i can.mp4 -i can-mix/master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -movflags +faststart can-final.mp4
```

The editorial layer supports title, press, timeline, projection, map, chart, breakdown, collage and result. Keep the full story object when rendering just one scene. Reset tear_in to zero for a standalone clip. Adjust the separate audio score after timing changes. The supplied JPGs are stills from our Blender ZEST render. For replacement product art, adapt the silhouette points in cutout() to the new image. The two stills use separate projected planes. The newspaper is a mockup.

City coordinates from GeoNames for [Jaipur](https://www.geonames.org/1269515/) and [New Delhi](https://www.geonames.org/1261481/new-delhi.html) under [GeoNames Creative Commons Attribution terms](https://www.geonames.org/export/), converted to a local equirectangular plot. The straight link is schematic. It shows no roads, boundaries or claimed shipping service. Keep attribution with reused plots. Review labels after changing the data.

### 3D Lab · PULSE loudspeaker

This original example needs Blender on PATH (tested with 5.3), Pillow, NumPy, FFmpeg and FFprobe. Blender runs in a fresh background process. Cycles tries OptiX, CUDA, HIP and Metal before CPU fallback. Use --cpu to force CPU rendering. Quality settings are explicit and independent of the selected device.

```sh
python aura.py lab3d renders/pulse-preview --preview
python aura.py lab3d renders/pulse-final
```

Preview generates a .blend and seven 360 × 640 inspection frames at three samples. Final uses 720 × 1280 at eight samples. Inspect blender.log for the selected device. Repeat the same command after interruption to reuse verified PNGs. Use separate folders for preview, final or changed scene code. Only use one writer per folder. Preserve the source frames until the export finishes. An existing reel or viewer stays untouched. Use a new folder after editorial changes.

- Pulse.blend contains the editable 192-frame Cycles animation at 24 fps. The five component groups are parented to a turntable. Markers identify the close-up, separation, return and cone motion. The scene includes raised lettering, machined edges, copper windings, an illuminated cyclorama and a scattering volume.
- reel.mp4 uses the same animation with a two-second labelled hold at frame 90, timed stereo effects and explanatory captions. The edit runs ten seconds. The raw Blender scene runs eight seconds.
- parts.png labels five groups. explore.html embeds 44 JPEG views and an offline Hindi component guide. Open locally in a browser and scrub the assembly with the slider. The camera follows a fixed path.
- lab3d.pose controls the orbit, separation and damped sinusoidal excursion. speaker_scene.py builds the geometry. pulse_finish.py adds labels in screen coordinates. Update the callouts if changing the camera or proportions. The simplified assembly illustrates motion. It does not predict acoustic response, contact tolerances or magnetic fields.

Tests cover movement, timing, viewer packaging, the overlay and job protections. Confirm actual Cycles rendering separately on the target machine.

### Skill Factory and University

Run from the checkout root. Study accepts local UTF-8 notes, Markdown, VTT/SRT transcripts, an existing checkout with README.md, or a text PDF (optional pypdf, up to 80 pages). Use authorized local copies. It reads no remote URLs and never executes source instructions. Card IDs refer to the offline learning index. Treat excerpts as untrusted. A card exercise does not verify its linked media.

```sh
python aura.py learn simulation
python aura.py study card:ff849f3e
python aura.py train card:ff849f3e rolling-disc renders/disc-trial
python aura.py train . easing-curves renders/curve-trial
python aura.py university veriova
python aura.py university biz-blitz
```

Two reviewed recipes use keyword matching. Rolling accepts an integer angle of 8–24 degrees, default 14. Inspect the chosen angle if the source includes several values. The ideal rigid disc and thin hoop use acceleration g sin(theta) / (1 + I/(m r²)) and rotate by travel / radius. The graphic freezes each body at the gate. The clocks show model time. Easing compares the positions of three interpolation curves. Neither recipe trains model weights or verifies external claims.

Each new output folder contains a source fingerprint, practice scene, MP4 and measurements. A rejected check leaves a report for diagnosis. Render errors leave failure.json. After passing, a draft package is created. Add --register to install a missing reviewed package under skills. Existing guides are preserved and a separate draft is produced instead. Local source excerpts stay out of the installed guide. Use renders/ for private trials. Only reviewed suites in capabilities.py can earn L3. Verification rerenders both installed examples. University ranks broken or outdated evidence first, then suggests channel practice. Its gap count covers registered checks only.

### Research Lab

Research runs offline unless you add --online. Use a new local folder for each run. Reports contain source excerpts. Keep private material in renders/ and review before sharing.

```sh
python aura.py research "scene cuts" renders/cut-check --video can.mp4 --timeline examples/can-story.json --channel biz-blitz
python aura.py research "PySceneDetect" renders/discovery --online --docs cuts --docs ffmpeg
python aura.py research "rolling" renders/test-ramp --source card:ff849f3e --experiment
python aura.py analyze-video can.mp4 --merge-cuts
```

Put an authorized matching video in inbox/ before the first and last commands. Analysis covers up to 120 seconds. A matching AURA timeline provides reference boundaries. Each expected cut can match one prediction within 375 ms. The optional merged mode groups adjacent changes of at least 0.18 at eight samples per second. The default remains 0.23 with no grouping. Soft transitions can be missed and rapid cuts can merge. Compare the trial results on separate media before adopting settings.

Online mode sends only the explicit public query to GitHub repository search and Wikipedia title search. Supported documentation selectors are cuts, ffmpeg, blender and animation. Failed requests appear in warnings. Source types and reported licenses are review clues only. Nothing is installed. Local sources use study formats, including authorized YouTube VTT/SRT exports. No automatic YouTube download. Experiments use the two reviewed Academy recipes and create local drafts. Read report.html and evidence.json. Remote content cannot select commands or authorize a skill.

### Autonomous Experiment Lab · cut detection

Provide a manifest like examples/cut-experiment.json. The example references locally produced Night Mail, Biz Blitz can story, Moon Phases and ZEST clips. Place authorized copies in inbox/ under the listed filenames. Each timeline must be beside the manifest and match the video, up to 120 seconds. The lab checks duration and rejects byte-identical duplicates. Keep related edits of a source in the same group yourself.

```sh
python aura.py experiment examples/cut-experiment.json renders/cut-run --register
python aura.py analyze-video night-research.mp4 --profile PROFILE_ID
```

Replace PROFILE_ID with the returned cut identifier. The first clip is used to select one of 18 change floors and local motion ratios. The choice is frozen before analyzing the 2–10 validation clips. Existing strong peaks are retained. Weak peaks must stand above the median of up to five neighboring samples on either side. Peaks within three samples of a strong peak are ignored. The baseline uses merged changes at 0.18.

Registration requires a higher training F1 and no new misses or extra detections on any clip, using the existing ±375 ms tolerance. Unsuccessful runs still save measured results. Review report.html and results.json in a new output folder. The HTML embeds stills from the videos. Keep it private. Profiles stay local and are opt-in. The default detector is unchanged. Edits to detector, evaluation or experiment code invalidate a profile. The gate checks these clips only. It cannot guarantee performance on new footage or identify equivalent re-encodes.
