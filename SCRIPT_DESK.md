# AURA production desk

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
