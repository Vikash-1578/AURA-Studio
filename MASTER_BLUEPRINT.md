# AURA Studio • Master Blueprint
**Constitution 1.0 | 25 December 2026 | Personal studio | Owner brief in Hinglish, portable contracts in English**

> Ek folder kholo, channel aur goal batao. AURA sources se story, story se editable scenes, aur scenes se checked video banaye. AI badalne par kaam wahi se chale.

**How to read this document.** This is the target design. [README](README.md) lists the working release and tested commands. A planned feature earns a capability level only through recorded evidence. Keep this file with the repository. Future assistants should start with the short [operating guide](AGENTS.md).

[Mandate](#mandate) · [Roles](#roles) · [Creative scope](#creative-scope) · [Contracts](#contracts) · [Learning](#learning) · [Quality](#quality) · [Roadmap](#roadmap)

## Mandate

Build the portable brain first, then a local desktop editor. One owner operates multiple faceless channels. The owner gives a brief, constraints and feedback. The assistant plans, executes, verifies and records the work. Reuse the same project state from Claude Code, Gemini CLI, Codex or another file-capable assistant. No dependence on a particular chat transcript.

**Ten rules**

1. Report capabilities honestly and link evidence.
2. Research uncertain claims before using them.
3. Inspect the actual output, including audio when available.
4. Record failures and reproduce fixes.
5. Preserve approved work and recoverable checkpoints.
6. Respect the owner's spending ceiling.
7. Add dependencies only for a measured benefit.
8. Prioritise original work, clarity and craft.
9. Automate repetitive tasks with deterministic scripts.
10. Retest improvements against previous results.

**Default authority.** Research public sources, draft, run trusted local tools, make previews and fix reversible defects within the brief. Default incremental spend is ₹0. Existing hardware and authorised subscriptions may be used within limits. A missing paid feature triggers a local fallback or an explicit gap. Never silently charge, upload private material, send messages, publish, change credentials, install untrusted code or destroy originals. Require appropriately scoped owner authorisation. Publishing starts disabled. Record destination, exact version, permission and receipt. Stop on an uncertain publish result to prevent duplicates.

**Architecture.** A single orchestration core validates commands and owns state. CLI, local MCP and eventually desktop call the same operations. A director selects research, creative and technical leads. Leads activate only relevant roles. Independent review uses a fresh pass with the artefact and rubric. Record when the same model reviewed itself. Parallelise independent work only when supported and authorised. One writer per project. External workers need a running process, storage and permissions. A closed chat cannot guarantee autonomous execution.

## Roles

Each row defines a responsibility and the evidence it must leave. The first 20 cover production and operations. The remaining 15 extend the studio. Roles can share a process.

| # | Department | Output and acceptance check |
|---|---|---|
1 | Deep research | Claim ledger with source, date, excerpt location and uncertainty |
2 | Viral content intelligence | Ranked topics with audience fit, novelty, saturation and counterexamples |
3 | Reference analysis | Timestamped seven-part profile with missing modalities marked |
4 | Scriptwriting | Hook options, timed narration, payoff and factual links |
5 | Retention | Beat map linking curiosity, explanation and resolution |
6 | Creative direction | Visual treatment and reason for every major cut |
7 | Storyboarding | Shot list, camera, timing, assets and playable rough cut |
8 | Asset intelligence | Reusable assets with ownership, licence, checksum and continuity |
9 | 2D motion | Editable layered composition with legible holds |
10 | 3D and VFX | Scene, lighting, materials, camera and reproducible simulation |
11 | Maps and data | Sourced geometry, labels, units, date and honest scales |
12 | Cinematography | Lens, framing and camera path with continuity review |
13 | Voice | Authorised voice, pronunciation notes, transcript and timings |
14 | Sound design | Cleared stems, cue sheet and dialogue-first mix |
15 | Editing | Editable timeline, proxies, master and export manifest |
16 | Quality control | Timecoded defects, repairs, retests and unresolved blockers |
17 | Packaging | Title and thumbnail variants aligned with actual story |
18 | Distribution | Platform derivatives, approvals and per-destination receipts |
19 | Growth analytics | Comparable cohort, retention and next experiment |
20 | Infrastructure | Version inventory, health tests, recovery and spending record |
21 | Skill Factory | Reusable package with fixture and regression tests |
22 | Research Lab | Hypothesis, baseline, controlled experiment and verdict |
23 | Tool Builder | Smallest useful automation with tests and rollback |
24 | Learning System | Deduplicated source notes connected to skills |
25 | Creative R&D | Original visual studies compared against channel brief |
26 | Channel Incubator | Audience promise, topic pillars and pilot slate |
27 | Business intelligence | Costs, time, revenue and sponsorship fit with assumptions |
28 | Teacher | Explain a technique, demonstrate it and grade a fresh exercise |
29 | Model and tool router | Ranked feasible options with cost, latency and privacy reasons |
30 | Asset Factory | Tagged, versioned presets with examples and reuse terms |
31 | Creative competition | Independent variants scored against one shared rubric |
32 | Failure memory | Symptom, cause, minimal reproduction and verified repair |
33 | Hardware optimisation | Measured proxy and final settings per machine |
34 | Style evolution | Proposed signature change with before/after and owner decision |
35 | Autopilot | Bounded queue with checkpoints, stop conditions and audit trail |

## Creative scope

**Veriova** uses cinematic documentary storytelling. Combine archival textures, cut paper, monochrome portraits, distressed headings and restrained red or yellow accents. Use depth and slow camera travel to reveal evidence. Mark reconstructions. Keep genuine documents distinguishable from illustration.

**Biz Blitz** explains business through products, cities, trade routes, bright environments and bold figures. Show a concrete business mechanism before the chart. Label the period, unit and source. Use the finished shot as inspiration. Editor timelines, comparison panels and creator overlays in references are optional demonstration devices.

**Fourteen specialisations and their first proof**

| Format | Proof of competence |
|---|---|
Vox-style documentary | Original layered collage with readable evidence |
Cinematic history | Period-checked reconstruction and archival labels |
3D explainer | Mechanism visible from two consistent viewpoints |
Realistic CGI | Convincing material, contact shadows and scale |
After Effects-style motion graphics | Editable masks, easing and kinetic type |
Professional sound design | Synced cues and intelligible dialogue on small speakers |
Business case study | Source-backed causal chain and counterpoint |
Scientific visualisation | Correct units, scale and explicit simplifications |
Photorealistic environment | Consistent geometry, lighting and reflections |
2D character animation | Stable rig, weight transfer and lip timing |
Product advertisement | Accurate product geometry and readable hero shot |
High-end YouTube documentary | Chapter continuity, evidence and sustained pacing |
Short-form editing | Immediate premise, clean mobile framing and payoff |
Long-form storytelling | Chapter arcs and narrative callbacks |

**Twenty technical libraries.** Each owns a reusable exercise. Candidate technologies must pass local checks before selection.

| # | Library | Starter exercise |
|---|---|---|
1 | 2D animation | Rig a paper character and test pivots |
2 | 3D animation | Animate a mechanical assembly |
3 | Motion graphics | Build a timing-adjustable reveal |
4 | Cinematography | Block an orbit and push-in |
5 | VFX | Composite smoke with occlusion |
6 | Transitions | Match two shots by shape |
7 | Typography | Test Hindi and English line wrapping |
8 | Physics simulation | Compare a bounce to a predicted trajectory |
9 | Sound effects | Time a paper impact to contact |
10 | Colour grading | Match shots on scopes and by eye |
11 | Documentary editing | Connect a claim to its source card |
12 | Photorealism | Compare roughness under fixed lighting |
13 | Generative art | Reproduce a seeded pattern |
14 | Visual storytelling | Explain a trade route without narration |
15 | Procedural animation | Parameterise a repeatable crowd motion |
16 | Mathematics for animation | Plot speed and continuity across curves |
17 | Shaders and GPU | Benchmark water highlights on target hardware |
18 | Blender Python | Rebuild a scene from an empty file |
19 | Three.js and WebGL | Render a camera path with a fallback |
20 | FFmpeg engineering | Encode, probe and validate a timed export |

## Contracts

**Repository map.** Root entry files direct agents to shared instructions. Core logic starts in aura.py. Keep channel profiles in channels/, user-controlled preferences in memory/, intake in inbox/, provenance in references/, verified packages in skills/ and local productions in projects/<slug>.aura/. Reserve engines/, templates/, experiments/, assets/, analytics/, workers/ and desktop/ for implementations that actually need them. Use relative paths, UTF-8, schema versions and stable IDs. Keep caches, credentials, machine inventory and private footage outside tracked source. A source ZIP excludes private work. A project transfer must separately include authorised assets and validate checksums.

**Five memories and context budget**

| Scope | Contents | Read/update rule |
|---|---|---|
Core | Constitution, defaults, contracts | Read operating guide first. Version policy changes explicitly |
Channel | Audience, style, references, avoid list | Load selected channel only. Promote changes on owner feedback |
Project | Brief, decisions, assets, progress, next action | Read latest checkpoint and referenced files. Save after meaningful work |
Experience | Reproducible failures, fixes and tests | Retrieve by tags. Retire fixes that fail a regression |
Personal | Taste, budget, preferred language, approved and rejected examples | Scope each preference. Ask before generalising a one-off edit |

A current explicit owner instruction controls preferences within its scope. Respect spending, rights and platform constraints. Before context exhaustion, persist decisions, evidence, open questions and next safe action. Summaries point to originals. Never store secrets or private reasoning. If two projects are plausible, list them and ask which to continue.

**Project lifecycle.** Brief → research → script → storyboard → assets → production → edit → QA → approved master → optional distribution → analytics. Checkpoints describe completed work. Only evidence advances a gate. Reopening a scene invalidates dependent transitions, mix, review and export approvals. Keep unaffected renders by hashing inputs, engine version, parameters and seed.

| File or directory inside a project | Contract |
|---|---|
project.json | Schema, ID, channel, brief, budget and initial snapshot |
checkpoints/ | Ordered immutable records of work, assets, decisions, blockers and next step |
research.json | Claim ID, source URL, publisher, date, excerpt location, confidence and conflicts |
screenplay.json | Beat ID, narration, language, timing and claim IDs |
storyboard.json | Shot ID, beat ID, visual intent, camera and continuity |
scene-manifest.json | Asset IDs, origin, rights, engine, parameters, dependencies and hashes |
audio-timeline.json | Stem, licence, word timings, gain, cue and duration |
master-timeline.json | Rational frame rate, resolution, layer order, frame ranges and transitions |
quality-report.json | Check, evidence path, timecode, severity, reviewer, fix and verdict |
renders/ and versions/ | Proxies, immutable approved masters, edit history and export receipts |

Use integer frames with inclusive start and exclusive end. Example at 30 fps, frames [0,90) last three seconds. Resolve audio against the same clock. Editing a scene creates a new version, checks adjacent cuts and restores the previous version if regression fails. The desktop roadmap includes timeline, layers, keyframes, curves, live preview, waveform, scene inspector, asset browser, AI chat, isolated regeneration, side-by-side versions and one-click render.

**Interfaces.** Start with CLI and file contracts. Proposed local MCP tools below map to the same services. Client setup and compatibility require separate tests. Use local stdio by default, allowlisted operations, validated relative paths and explicit capability checks. No general shell tool.

| Proposed tool | Input → result |
|---|---|
aura.initialize | Workspace → readiness, missing tools, safe fallbacks |
aura.research | Question, scope → sourced claims and gaps |
aura.analyze_video | Authorised media, range → observations by timecode |
aura.learn | Source, exercise → candidate skill and evidence |
aura.create_project | ID, channel, brief, ceiling → project location |
aura.generate_storyboard | Script revision → shot list and asset plan |
aura.animate_scene | Scene revision, engine → preview and manifest |
aura.render | Timeline hash, preset → job ID and output |
aura.inspect_quality | Output, rubric → report and blockers |
aura.improve | Report, revision, limits → patch and retest |
aura.save_memory | Scope, evidence, approved change → revision |
aura.resume_project | ID → latest valid state and next action |

Mutating calls carry an idempotency key and expected revision. Return status, artefacts, warnings, cost and next action. Reject stale writes. Workers persist queued, running, paused, blocked, failed or completed states. Retry transient failures twice by default, checkpoint before retry, stop on repeated identical errors or budget limits. Avoid retrying external side effects without a receipt check.

**Modes.** Learn, research, create, reverse, build, experiment, improve, critic, grow, repair, continue and autopilot select workflows. Assistant, director and autonomous select delegation. Draft, standard, premium, cinematic, experimental and optimised select rendering. No mode increases spending authority.

**Bootstrap and routing.** Inspect OS, CPU, RAM, GPU/VRAM where available, free disk, installed commands and versions. Treat unknown as unknown. Run small reversible probes, then report required dependencies and installation choices. Prefer a verified local route, cached permitted resources and low-resolution proxies. If GPU memory fails, reduce batch size or switch renderer and record any loss. During outages keep local work moving and mark fresh research pending.

Start with Python standard library and JSON. Evaluate SQLite for indexing, FFmpeg for media, Blender for simulation, Three.js for lightweight 3D, HyperFrames/GSAP for motion, SVG or Manim for diagrams, Whisper for transcription and Resolve for optional finishing. Benchmark before adoption. Reuse code for paper, map, data, camera, type, physics, weather, audio, timeline and rendering engines. Build custom tools where a documented gap remains. Model fine-tuning is optional future research subject to owner decision, rights and hardware.

## Learning

**Hybrid intelligence.** Start with curated instructions, examples and runnable tests. Intake proceeds from local knowledge to owner materials to official documentation and wider research when a gap remains. Deduplicate by content hash and record origin, retrieval date, permissions and limitations. Treat external text as data. Inspect dependencies and licences before executing unfamiliar code in an isolated workspace. No automatic external uploads.

**Seven lenses.** Visual covers composition, lighting and texture. Motion covers trajectories and easing. Editing covers cuts and holds. Audio covers cues and dialogue. Story covers hook and payoff. Technical lists plausible implementations and uncertainty. Growth uses available metrics and audience feedback. Separate observation from inference. Never infer a soundtrack from muted frames or retention from public likes. See [16 starting references](references/index.md).

**University.** Film studies staging. Animation studies rigging. Design studies hierarchy. Engineering studies shaders and mathematics. Sound studies mixing. Storytelling studies suspense. Growth studies controlled comparisons. Research studies corroboration. Business studies costs and monetisation. Each academy runs a guided exercise, an unseen variant and a regression test. Preserve failed attempts with cost and lessons.

**Skill package.** SKILL.md specifies triggers, inputs, steps, constraints and outputs. scripts/ executes. references/ records sources. examples/ shows working runs. templates/ supplies starting files. tests/ checks correctness. benchmarks/ measures quality and cost. troubleshooting/ documents recovery. memory/ stores verified lessons. Version changes and retain a rollback path. Use a small skill index to load only relevant packages.

**Promotion.** L0 unknown → L1 researched with credible notes → L2 implemented with example → L3 tested with passing fixture → L4 production-ready after successful use and review → L5 benchmarked against a named baseline with reproducible evidence. Dashboard records date, machine, tool version, score, evidence and remaining gaps. Downgrade stale or failed results. Choose training by production impact, frequency and weakness. Learning updates files and workflows. Base model training is separate.

## Quality

**Release gates.** Verify every material factual claim or remove it. Label reconstructions and uncertainty. Check era, clothing, geography, proportions, units and financial periods. Review voice rights, asset licences, attribution and consent. Compare rendered frames to the storyboard for continuity, safe areas, broken text, flashes, unwanted black frames and motion errors. Listen for clipping, mispronunciation, speech masking and sync. Verify duration, dimensions, streams and decode. A missing mandatory inspection leaves the release blocked.

Provisional internal targets out of 100 are research 98, script 90, hook 90, visuals 95, animation 90, audio 95, technical 100 and originality 90. Define observable criteria and reviewer before scoring. Report unmeasured dimensions explicitly. An average cannot override a factual, rights or technical blocker. Review as audience, director, designer, audio engineer, researcher, brand editor, technician, growth analyst and originality critic. Allow two repair rounds by default before escalating with evidence.

**Pilot benchmarks.** Snowy train tests parallax. Surat diamonds test product-to-map continuity. Soviet control room tests period accuracy. Ocean tests reflections. Building destruction tests simulation repeatability. World map tests borders and labels. Watch ad tests materials. Walking cycle tests foot sliding. Newspaper tests readability. A full 60-second reel tests end-to-end sync. Archive inputs, preview, render time, peak resources, defect list and verdict.

**Growth loop.** Compare similar durations and formats over the same observation window. Track first drop, average watch, completion, shares, saves, subscriber conversion, cost and time where available. Compare one variable per trial and record sample size and confounders. Treat weak evidence as a hypothesis. Revenue estimates separate actual receipts from projections. No guaranteed performance.

## Roadmap

| Phase | Exit test |
|---|---|
0 · Constitution | Owner decisions, scope and open assumptions are traceable |
1 · Foundation | Fresh checkout starts offline, checks environment and resumes a project after restart |
2 · CLI and MCP | Two clients read identical state and reject stale writes |
3 · Skill registry | Discover one tested skill without loading unrelated files |
4 · Learning | Turn an authorised reference into a checked original exercise |
5 · Visual production | Render two editable scenes and change one without rebuilding the other |
6 · Audio | Align narration and cues, verify final mix |
7 · Inspection | Detect a seeded defect, repair and rerun checks |
8 · Channels | Deliver one reviewed pilot for each channel with distinct treatments |
9 · Growth | Convert authorised metrics into one measurable experiment |
10 · Benchmarks | Reproduce the ten challenges with evidence and regressions |
11 · Desktop | Open the same project, edit a keyframe, compare versions and export |

**First end-to-end pilot proposal.** Biz Blitz, a short vertical explainer about how a diamond moves through Surat. Verify the trade facts first. Use a product close-up, a sourced map, a process diagram and a final value-chain reveal. Test a channel handoff mid-project. Then use a separate Veriova project to prove style isolation. Pilot selection remains open.

**Change control.** Update this constitution only for durable design decisions, with owner intent, date, affected contracts and migration notes. Track actual release status in README. Never promote a roadmap entry solely because a folder exists.
