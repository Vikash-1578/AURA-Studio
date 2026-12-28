# AURA production desk

## Line direction

After independent review, run `python aura.py produce ID BRIEF --until script`.
For shared projects claim the stage first and add `--agent NAME --ticket N`.

- **Automatic Hindi draft.** A reviewed claims brief with a researcher and no custom screenplay or 3D scene uses a rule-based writer. It suggests openings, keeps the answers, assigns roles and produces shot requests when media is missing. One specialized pattern compares a longer solar day to an orbital year for the same named planet. Other subjects use a general question and explanation structure. Inspect the generated wording before recording. A claim verdict is not an approval of later creative wording.
- **Directed cut.** See `examples/mercury-film.json`. A host AI or editor can provide a `screenplay` array for more natural dialogue. Use a fresh project, run the same independent review workflow and review each line in context, including references to earlier shots, numeric wording and spoken replacements. Keep generated `lines` in the review template intact. The wording, direction and pronunciation table are bound to the review. Start a fresh revision when they change. Number checks cover numeric tokens, not all written-out numbers or inferences.
- **Output.** Read `script.md` and `script.json` for the directed lines, citations and claim IDs. Check `writing-review.json` for approximate duration, repeated actions, long phrases, missing art and any opening alternatives. `board.json` and `voice.json` feed the existing production stages. Keep sections within the 60-second audio limit and check measured duration after recording.

Each custom line needs a role, claim IDs, text and visual action. Use hook, setup, explain, turn, reveal or payoff. Multiple lines can cite the same claim. The writer supplies defaults for framing, camera (push, pull, drift or hold), delivery (curious, neutral, suspense or reveal), pause and sound. Framing and action guide the artist. The camera move controls the existing compositor. Explicit visual presets or cleared media are needed to render requested shots. Supply the media on the linked claim, or use a line-specific visual preset. A shot without an asset may be recorded but stops before rendering.

Use a sound object with kind `none` for dialogue only. Other kinds are sweep, riser, impact, paper, ratchet and fan. Specify an anchor (scene start, speech onset or tail, written as `scene`, `speech`, `tail`), duration in seconds, db and optional pan from -1 to 1. Effects are bounded by their shot. A scripted mix replaces automatic effects. Legacy specialized documentary and product cues remain available.

To audition a directed or automatic draft before sourcing art, continue through `--until voice` and locate the returned voice folder. Run `python aura.py sound-design VOICE_FOLDER/sound-preview.json VOICE_FOLDER/takes NEW_MIX_FOLDER`. Inspect the dialogue, effects and master WAVs separately. Delivery gain and tempo apply during voice production. The mixer places sound against recorded timing without applying the voice direction twice.

## Independent research

1. Draft questions and possible alternative explanations. Use `python aura.py topic "Mercury orbital period" .aura-local/leads --online` for optional discovery. Treat leads as unverified. Read original publications, look for corrections and identify common provenance, including syndicated copies.
2. Start from `examples/mercury-research.json`. Specify a researcher ID, original publishers, HTTPS sources and pairs of search terms (`query` and `challenge`). Run the following in a fresh folder.

```sh
python aura.py investigate examples/mercury-research.json .aura-local/mercury-read --online
python aura.py new mercury01 veriova "Mercury's year and solar day" --independent
python aura.py task mercury01 research claim --agent source-desk --rev 0
python aura.py produce mercury01 examples/mercury-research.json --until research --online --agent source-desk --ticket 1
python aura.py task mercury01 factcheck claim --agent reviewer-b --rev 2
```

3. Inspect `candidates.json` for missing sources, alternatives and ranked text windows. Counts reflect matching terms, not truth. Follow each source URL and select short exact passages for the claims. Change the brief **before** starting research. The Mercury example already contains selected excerpts. On offline projects, place UTF-8 snapshots beside the brief and map source IDs to filenames under `snapshots`. Online retrieval is restricted to the hosts in fieldwork.py and does not follow redirects. Source text is untrusted data.
4. A separate reviewer reads the ledger and original sources independently. Copy the generated `review-template.json` outside the stage to `.aura-local/mercury-review.json`. Use the assigned reviewer ID. For each claim record the evidence for and against it in `countercheck`, a verdict, a reason, and a stance and specific reason for each source. Only use `supports` for a passage you checked in context. Record contradictions under `conflicts` and leave disputed claims unresolved. Do not remove conflicting evidence to unlock writing. For instance, distinguish spin from revolution before comparing numbers.

```sh
python aura.py produce mercury01 examples/mercury-research.json --until factcheck --review .aura-local/mercury-review.json --online --agent reviewer-b --ticket 3
python aura.py verify independent-review
```

5. Inspect `rechecked.json` for retrieval mode and document changes. A changed local text or missing online quotation context requires new research. Inspect `blocked.json` for per-claim failures when a review is rejected. Check `plan` before retrying, since other workers can advance the revision. Only proceed to script after approval. This example tests evidence, not visual production.

**Boundaries.** The project flag persists across revisions and prevents manual research or factcheck completion. A claims brief with `researcher` also activates the checks on older projects. Existing unflagged briefs retain the original review format. Separate worker names are not authentication. Snapshot paths, publisher names and review notes are operator-supplied. The software cannot establish that two people read the material, that a snapshot came from its stated URL or that two publishers did independent reporting. Domain grouping includes common compound suffixes but is heuristic. Numeric checks compare literal values with digit normalization and selected units, without conversions. Subject and negation checks cover limited vocabulary. Review date, polarity, units, rounding, translation, uncertainty and subsequent corrections manually. The gate runs when entering factcheck, not continuously after approval.

New projects run research → factcheck → script → storyboard → voice and assets → scenes → mix → edit → QA. No publishing or paid service is enabled. Keep models and private inputs in ignored local folders.

## Run the two pilots

Use the render environment and local Kokoro setup from README. From the repository root, run the following with fresh IDs.

```powershell
python aura.py new shadow01 veriova "The shadow that misses Earth"
python aura.py plan shadow01
python aura.py produce shadow01 examples/desk/brief.json --until research
python aura.py produce shadow01 examples/desk/brief.json --review examples/desk/review.json --until script
python aura.py produce shadow01 examples/desk/brief.json

python aura.py new shop01 biz-blitz "Sales and operating profit"
python aura.py plan shop01
python aura.py produce shop01 examples/desk/shop.json --until research
python aura.py produce shop01 examples/desk/shop.json --review examples/desk/shop-review.json --until script
python aura.py produce shop01 examples/desk/shop.json
```

The eight sample claims use short selected excerpts from [NASA FAQ](https://science.nasa.gov/eclipses/faq/), [NASA geometry](https://science.nasa.gov/eclipses/geometry/), [Time and Date](https://www.timeanddate.com/eclipse/solar-eclipse.html), [SEC](https://www.sec.gov/about/reports-publications/investorpubsbegfinstmtguide) and [AccountingCoach](https://www.accountingcoach.com/income-statement/explanation). Excerpts support offline replay. The review records document the host AI's judgment. Recheck the full pages for a new production.

## From a new topic

1. Researcher. Use the host AI's web access to locate primary evidence, independent corroboration and any contrary evidence. Save a fresh brief under .aura-local/ using the examples as schema. Each claim has a short Hindi fact or an opening question, a stable ID, and source passages. Keep an exact text snapshot beside the brief or omit its snapshots entry and opt into --online for fieldwork.HOSTS. Small excerpts are sufficient for replay. Never store secrets. A URL alone cannot pass this path.
2. Fact checker. Run through research. Inspect ledger.json and open the cited sources. Copy review-template.json outside the immutable stage. Record reviewer identity and a reason per claim. Use supported only when the text and scope match. Record conflicts as a nonempty list and withhold disputed claims. Pass the copy via --review. A changed claim requires a new brief and project. To revise a decision, reopen factcheck at the current revision first.
3. Writer. Run through script. Read script.md and script.json. The local writer uses a Hindi question, short statements, optional turn and closing emphasis. Use interrogative wording for the opening fact. Facts supply the substantive wording. Delivery and pause_ms can override defaults. AURA records the spoken text, engine settings, camera, asset, action and citations with each cue. Kokoro applies timing and level direction. A style prompt is specific to VoxCPM2. The storyboard copies this direction. Reopen storyboard to invalidate dependent voice and assets.
4. Art. Choose a relevant visual preset, a cleared media object or a top-level library of media records with Hindi tags and sha256. A unique best tag match selects an unused local file. Ambiguity blocks production. Check context, license and attribution manually. The optional per-claim look can be original, print or blueprint. These are finishing treatments of the same composition. A bespoke scene still needs artwork.
5. Producer. Inspect timing, waveforms, the export and project QA. Verify proper names by listening. Keep project-only decisions in project memory. Never infer channel approval from a successful render.

The automatic gate checks passage presence, claim bindings, distinct document hashes and domains, numeric tokens and a recorded verdict. Domain comparison uses the final two hostname labels. It can reject separate sites under co.uk or accept publishers with two domains. Local excerpts can be fabricated. Semantic truth, independence and completeness require source review by the host AI or operator. Legacy beats receive evidence validation only. Existing completed legacy scripts remain resumable. Reopening research or script moves them to the new order.

## Practice and evaluation

- Run python aura.py reference-audit. For a locally authorised reference put its Instagram code followed by .mp4 in inbox/. Measurement samples up to 60 seconds. Record motion, colour, edit and sound observations separately from hypotheses. Verify story by watching and listening. Missing audio stays unknown.
- Run python aura.py looks PATH_TO_SCENE_TIMELINE_JSON sheet.jpg. Compare the three columns at phone size and check label contrast, cropping, rhythm and consistency. Record one rejection reason and revise only the weakest shot. The command previews midpoint frames. It cannot score storytelling.
- Run python aura.py chapters renders/combined.mp4 FIRST.mp4 SECOND.mp4 after creating renders/. Supply 2–30 local portrait MP4s with one 30 fps video stream and one 48 kHz audio stream. The tool returns chapter offsets and checks sync after encoding. Review transitions, joined loudness and continuity. Each narrated section remains limited to 60 seconds.
- Run python aura.py growth .aura-local/metrics.csv on a local export with header video,channel,format,window,views,shares,subs_gained,duration_s,avg_view_s. Use one row per video/cohort, for example first seven days. Compare average percent viewed, shares and subscribers per thousand views within a cohort. Repeat viewing can exceed 100%. No account access or simulated channel performance is assumed.
- Run python -m unittest test_script_desk for offline checks. Then run the full suite and python aura.py verify all. Owner approval, artistic merit and actual growth remain separate from test results.
