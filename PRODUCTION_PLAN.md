# AURA production plan · 26 December 2026

This is an execution order for the [constitution](MASTER_BLUEPRINT.md). Keep the [technical audit](PROGRESS.md) separate from creative approval. Start at commit d3aa31b. All milestones below are planned. The first work item is V1.

## Decision record

The owner rejected the Dyatlov preview and its voice. Preserve the cut as a comparison. It spent 9.3 of 18.13 seconds on one schematic without explaining its marks. The reason for the voice rejection is still open. Record the listener's words before diagnosing it. The pilot order below is proposed. Reuse the existing CLI, projects, ledgers, MCP and rendering tests. Keep publication off and incremental spend at ₹0. Keep private references, media, generated takes and models out of Git.

Each milestone leaves a playable example or a reproducible check, its inputs, versions, elapsed time, resource use, defects and next action. Use project revisions and store local artifact paths with hashes. Record technical pass, editorial review and owner preference separately. Mark pending reviews explicitly. Never infer approval from a successful export. After two unsuccessful revisions, document the blocker and test a different approach before spending more on variants.

## V1 · Hear the difference first

1. Preserve the old MP4, the isolated dialogue and original takes. Trace direction.py, voice_edit.py, sound_design.py and orchestrator.py. The mix reads numbered WAVs and applies timing. Trace every gain, tempo, pause and effect to prevent duplicate processing. Confirm which changes survive MP4 export with a known test cue.
2. Test local Kokoro and VoxCPM2 separately. Record model revision, speaker or style, language, peak VRAM, wall time and error. Cached weights and CUDA detection do not prove a working voice. If an engine fails, keep its diagnostic and proceed with the working engine. No silent provider change.
3. Use identical copy for the first comparison. Suggested performance exercise in Hindi, independent of documentary claims — “रात के दो बज रहे थे। बाहर सिर्फ़ हवा की आवाज़ थी। फिर अचानक, सब शांत हो गया।” Use one restrained and one tense reading per working engine. Keep the raw takes. Compare the best two anonymously at matched loudness. Include the original cut separately as context.
4. Check natural pauses, emphasis, sibilance, robotic rhythm, word endings and unwanted pitch jumps. Stress-test the winner on names, dates, numbers and a longer unseen sentence. Use transcription to flag omissions. Listen to the actual WAV and exported MP4 on headphones and a small speaker where available. Mark any unheard format pending.
5. Compare dry versus lightly processed versions of the same performance. Apply EQ, compression or de-essing only to address a specific audible defect. Compare speech alone and under ambience. Reject masking, repeated processing, clipping, timing drift or mistranscribed critical words. Save the chosen take and processing settings, including a dry option. Keep Veriova and Biz Blitz preferences separate. If neither voice is acceptable, report the gap before a full narrated film.

## V2 · Learn the references and build one editable sequence

In parallel with low-cost voice preparation, inventory the two owner-selected Veriova references and the Biz Blitz example. Preserve the remaining learning links separately. Record access, rights and missing modalities. Analyse accessible material by timestamp for visuals, motion, editing, audio, story, implementation hypotheses and available growth evidence. Do not infer performance from aesthetics or claim to have heard unavailable audio. Use an original exercise while references are unavailable. Label style match pending.

Rework 10–12 seconds of Dyatlov before expanding the edit. Verify the factual line and image provenance first. Choose a question the visuals can answer. Make a silent animatic with two alternative openings, then test the preferred sequence with the selected voice.

| Proposed time | Screen action | Inspection |
|---|---|---|
| 0–3 s | Open tight on the tent photograph and reveal the full frame | The tent stays legible on a phone. Credit the archive and preserve documentary context. |
| 3–7 s | Locate the camp on a sourced relief map. Reveal only the labels needed for the narration. | Check position, scale and Hindi glyphs. Never imply an undocumented path. |
| 7–12 s | Change to a labelled terrain cross-section to explain a proposed mechanism | Distinguish hypothesis from fact. Use a simple diagram if accurate geometry is unavailable. |

Use Blender for genuine terrain depth if the shot benefits. Try HTML/SVG with HyperFrames for labels and staged diagram reveals. Compare to the existing renderer in a short low-resolution preview. Choose by clarity, editability and render cost. Use FFmpeg for assembly. Preserve editable sources and asset credits. Keep original photo content intact. Check composition, motion and narration alignment at normal playback. Reject unreadable labels, generic inserts, irrelevant motion or confusing geography. Review the revised cut beside the old one.

## V3 · Prove reuse and handoff

Define a versioned scene record with stable ID, frame range, rate, narration cue, factual references, rights, editable source, renderer version, dependencies and output hash. Add one renderer adapter at a time. Render two scenes, change a single label, prove the unchanged scene retained its hash and was not rendered again. Change a take length and verify dependent timing and final mux update. Interrupt a render and resume without overwriting approved media. Include missing-engine and corrupt-output tests.

Give a second available client only the checked-out repository and the authorised project state. It must identify the approved version, pending defect and next operation, resume and reject a stale write. Record exactly which clients ran. A CLI simulation does not establish Claude or Gemini compatibility. Keep short handoffs and load only relevant skills.

## V4 · Prove generalisation across both channels

- Veriova gets a 30–45 second pilot on a fresh topic chosen after the renderer is frozen. Biz Blitz gets a distinct business case with sourced units, dates and an editable chart. Keep the Surat diamond proposal available. Do not add topic-name branches. Record every manual intervention, failed search and missing asset.
- Start with a topic, compare independent sources, write an original timed script and link every factual beat to evidence. Flag disagreements and remove unsupported claims. Separate suggested media from cleared media. Verify subject, context, licence, attribution and reconstruction labels. Test fake URLs, irrelevant passages and mismatched images. A text match alone is insufficient.
- Review hook, coherence, speech, factual fidelity, phone readability and payoff. Compare both channel treatments and record owner feedback. Keep channel memory isolated. For any requested revision, provide before/after paths and timestamps. Only count a reusable workflow after another unseen subject passes without topic-specific code.

## V5 · Grow the studio after the pilots

Turn demonstrated techniques into skills with instructions, scripts, references, examples, templates, tests, benchmarks, troubleshooting and experience notes. In University and Research Lab, pick the weakest observed area, study a credible source, build an original exercise, compare against the previous output and retain only demonstrated improvements. Record rejected attempts. Tool Builder adds a new dependency, shader or native module only after a measured gap and a reproducible comparison.

Run the ten [blueprint challenges](MASTER_BLUEPRINT.md#quality) with evidence. Keep the 60-second integrated reel last. Feed authorised channel metrics into one controlled retention experiment. Record sample size and confounders. Separate observed revenue from estimates. Use those lessons for the channel incubator. Build the desktop timeline on the same scene record after partial rerender and handoff work. The first editor check opens an existing project, changes a keyframe, previews, compares and exports without losing the prior version.

## Handoff for the next session

Read AGENTS.md, this plan and the active project record. Start V1 with a read-only inventory of the rejected audio and local engines. Save a short, matched-volume listening comparison before rendering another full film. Report missing files, failed tests and listening gaps. Keep experimental changes reversible and run the regression suite before pushing code.
