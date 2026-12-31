# Reel: the whole film in one brief

Use this for every reel, Short or Facebook video on a channel. It joins the looks AURA already has, puts each spoken word on the screen, adds music and cut sounds, and finishes on the channel's real logo with buttons that light up as they are said.

```sh
python aura.py direct-voice voxcpm2 lines.json renders/x/voice --channel veriova
python aura.py reel plan   reel.json --voice renders/x/voice
python aura.py reel check  reel.json --voice renders/x/voice --media inbox/x
python aura.py reel still  reel.json renders/x/sheet.jpg --voice renders/x/voice --media inbox/x
python aura.py reel render reel.json renders/x/reel.mp4  --voice renders/x/voice --media inbox/x
```

Do them in that order. `plan` says how many seconds each line gives its pictures. Look at the `still` sheet and fix it before `render`.

## The voice

A channel with a `reference` has one fixed speaker ([voices](../voices/README.md)). Leave `--style` out. `timeline.json` lists `drift` for each line: above 0.2 means listen to it and make it again.

## The brief

```json
{
  "channel": "veriova",
  "for": "youtube",
  "mood": "mystery",
  "credits": {"sea.jpg": {"title": "...", "author": "...", "licence": "...", "source": "https://..."}},
  "pictures": {"wire": {"make": "photo", "file": "ship.jpg", "size": [760, 780]}},
  "parts": [
    {"line": 1, "shots": [
      {"photo": "sea.jpg", "zoom": [1, 1.15], "focus": [0.5, 0.4]},
      {"clip": "waves.webm", "at": 3}],
     "words": [{"text": "25 PEOPLE", "t": 0.4, "kind": "stamp", "box": "red", "turn": -4}]},
    {"line": 2, "look": "map", "step": 30, "scenes": ["a scene from prompts/map.md, with times from 0"]},
    {"line": 3, "look": "casefile", "step": 30, "scenes": ["a scene from prompts/casefile.md"]}
  ]
}
```

- `for` is `youtube` (ends on subscribe) or `meta` (Instagram and Facebook, ends on follow). `mood` is `mystery` or `business`.
- One part for each line except the last. The last line is the ending and draws itself.
- A part without `look` shows full-screen photographs or clips. A shot takes `zoom` from and to, `focus` and `to` as fractions, `crop` as `[left, top, right, bottom]` fractions, `grade` (`colour`, `mono`, `cold`), `full: false` for a wide picture, and `seconds`. Without `seconds` the shots share the line equally.
- Any other `look` takes that look's own scenes. Their times count from 0 at the start of the part. The last `end` is set for you.
- `words` are the few big words of a line. `t` counts from the start of the line. `kind` is `wipe`, `pop` or `stamp`; `colour` and `box` are `white`, `gold`, `amber`, `red`, `black`; `count: [0, 600]` with `#` in the text runs a figure.
- Captions sit at 1480. When a designed scene has its own words there, move them for that part with `capY`, for example 1700 or 300.

## What `check` refuses

These are the owner's corrections on earlier reels.

- Fewer than three looks, or less than 40% of the reel in real colour.
- A photograph that stays longer than 3.2 s, or a designed scene longer than 4.6 s.
- The same photograph in more than two lines.
- The same look for more than two lines in a row, or the same designed style more than twice.
- A last line with anything besides like, comment and subscribe or follow, or no question before it.
- The channel's name or handle written on the picture, or a file without a source and licence.

`check` cannot see whether the picture is the right one. Before `render`, ask of every shot: does it show what is being said? A person named in the line must be that person. A clock must not show another time than the one spoken. The first shot shows the subject itself, the ship, the person or the product, not scenery. A story from 1955 has no modern crowd, car or city in it. If no true picture exists, show the place or the thing and do not pretend.

## The script

Open on what people say about it. Put the question in the middle. Explain in short, everyday words. End on a question. Then the ending alone as the last line. A phrase the viewer has to hear twice is rewritten: not "a painted-over break cut it to two miles" but "her radio was broken, and nobody knew".

## Select visuals for a recorded script

Run this after fact review and voice direction. Keep the media library outside Git.

```sh
python aura.py reel direct library.json cut.json --voice voice --media media
python aura.py reel check cut.json --voice voice --media media
python aura.py reel still cut.json sheet.jpg --voice voice --media media
python aura.py reel render cut.json short.mp4 --voice voice --media media
```

Library example showing one record. Add enough distinct files for every spoken line except the closing CTA. Use the actual SHA-256 from the file you reviewed.

```json
{
  "channel": "veriova", "for": "youtube",
  "assets": [
    {
      "file": "reef.mp4", "kind": "illustration", "credit": "Studio",
      "heading": "Coral cross-section", "license": "Original",
      "origin": "Local artwork", "sha256": "REPLACE_WITH_DIGEST",
      "tags": ["coral", "reef", "मूंगा"], "avoid": ["coral snake"],
      "subjects": ["reef", "coral", "मूंगा"], "roles": ["cause"], "look": "loupe"
    }
  ]
}
```

- Use honest tags in the script language. The selector checks whole phrases, including Hindi vowel marks. It does not infer the subject from unlabelled footage. A supplied subjects list requires at least one hit. An avoid phrase vetoes the shot.
- Optional roles are hook, question, cause, contrast and measure. Without an explicit look, measurements and comparisons suggest a scope grid, detail words suggest a loupe, and other lines use full frame. The loupe magnifies the centre. Check the crop on the sheet.
- For Hindi narration supply a top-level captions list of Roman transliterations, one per voice cue including the question and CTA. Selection still uses the original text. Caption timing can be estimated from cue duration.
- The bounded search retains up to 128 partial sequences, reserves unique matches and prevents file reuse by digest. The normal reel rules still apply, including three looks and 0.7 to 3.2 seconds per single shot. Longer beats need manual splits.
- Inspect decisions, alternatives, close-score review flags and rejected files. Crop resolution and sampled contrast are technical checks. Verify factual relevance, rights and pacing yourself. When coverage fails, add reviewed media or revise the brief. Re-run direct to a new file after changing the voice timeline.

## Visual research before direct

Install optional dependencies in the active environment if absent (NumPy, OpenCV, Pillow, onnxruntime, tokenizers and FFmpeg). The first command downloads and hash-checks about 156 MB of Xenova CLIP ViT-B/32 files into the ignored local model directory. The model runs locally.

```sh
python -m reel.vision
python aura.py reel scout script.json ../candidates --voice voice --online
python aura.py reel direct ../candidates/library.json cut.json --voice voice --media ../candidates
```

With a voice folder the script supplies channel, for, mood and optional Roman captions. Timings and original words come from the recording except its closing CTA. Without voice use a beats list. For example, this short intake test does not meet the separate minimum duration for a finished reel.

```json
{"channel":"veriova","for":"youtube","beats":[
  {"text":"लाल पांडा कैसा दिखता है?","seconds":2.5},
  {"text":"The red panda in close-up","seconds":2.4},
  {"text":"What does 75% look like?","seconds":2.8}
]}
```

- Use a new output folder outside Git. Only use public subjects. Online discovery sends extracted phrases (potentially a whole short line) to Wikipedia and Wikimedia Commons. Hindi lookup needs an English article link. Pronouns, uncommon names and abstract sentences may need rewriting.
- Up to 30 beats. The search considers JPEG and WebM, downloads up to five attempts per subject, with a 90 MB per-file cap. Repeated subjects share results within one run. The library includes candidate URLs, licence metadata, source hashes, selection reasons and review gaps. Keep downloads out of source control.
- The metadata filter accepts CC0 and selected CC BY versions with matching links and authors. Set no_attribution to true for CC0-only external selections. Inspect the source page, creator, edits, attribution and other rights before publication. Copy the credits returned by reel check into the publication description when required.
- CLIP compares the portrait crop to the subject and three generic controls. Seven horizontal positions are considered for wide images. Video scoring samples three moments of the requested interval. Cosine scores are heuristics, not confidence percentages. The model cannot certify a historical event, identity, licence or scientific claim.
- An unambiguous percentage can produce an original proportion diagram. An explicit year interval can produce a timeline when no suitable file is available. Review the number, meaning and dates against independent evidence. Unsupported gaps stay open. Do not treat the resulting library as approval. Check the actual cut with reel check and reel still.

## Original illustrations from a script

Use **illustrate** when an illustration is appropriate. Preserve real evidence when a line requires a photograph, real person, archival event, or verifiable map. Review each illustration as a depiction, never as a source.

1. Pass the normal channel brief and --voice for exact cue timings. Without a recording, provide a beats array containing text and optional seconds (default 2.5). In script-only mode every beat gets a visual. In voice mode the last CTA stays separate.
2. AURA plans prompts, seeds and framing from the script. Signal, response, chemical-reaction, rhythm and synchrony metaphors can be drawn locally with OpenCV. Their pulses and particles are illustrative. Set literal to true on any line that should skip this matching.
3. For other subjects choose a trusted installed Diffusers directory with --model or use --prompts-only to get jobs.json. In the second workflow generate the missing stills with your image tool and supply those original PNGs as 01.png, 02.png, etc. The numbers refer to the original voice lines. Never give --art a folder of unverified web media.
4. With --model, --variants 2 or 3 ranks different seeds by local CLIP cosine similarity. Use python -m reel.vision to install its separate pinned weights first. Inspect the winning composition yourself. Highest relative similarity cannot guarantee a good depiction. The manifest records the scores.
5. Keep outputs, models and voice takes outside Git. The optional local generator needs torch, accelerate, diffusers, transformers and safetensors. For example, install the FP16 safetensors and pipeline configs from nota-ai/bk-sdm-tiny revision 0364108e53b7f7f4d2585e817a0b7a83dc261cfa under .aura-local/models/bk-sdm-tiny. Check model terms for your intended use. Generation uses local files only. Give an English topic and English visual directions when working with Hindi lines and English models.

```json
{
  "channel":"veriova", "for":"youtube", "topic":"Winter harbour",
  "beats":[{"text":"A lighthouse above basalt cliffs."}],
  "directions":{"1":{"visual":"A white lighthouse in a winter storm at sunset","literal":true}}
}
```

```sh
python aura.py reel illustrate script.json ../draft --prompts-only
python aura.py reel illustrate script.json ../local --model .aura-local/models/bk-sdm-tiny --variants 2
python aura.py reel illustrate film.json ../plates --voice ../voice --art ../originals
python aura.py reel direct ../plates/library.json ../cut.json --voice ../voice --media ../plates
```

Use check, still and render as above on a complete reel. Single-beat jobs are for concept previews. Recreate the illustration library when changing timed motion. If a selected image is inaccurate, change its visual direction and generate a new output folder.

### Reproduce the firefly example

The tracked example contains the script, source URLs, art direction and timing only. The original reviewed version used four separately generated paintings and five native motion illustrations. The commands below use your local model for those four paintings, so results differ. Review generated insect anatomy before use.

```sh
python aura.py direct-voice kokoro examples/fireflies-voice.json ../firefly-voice --channel veriova
python aura.py reel illustrate examples/fireflies-illustration.json ../firefly-art --voice ../firefly-voice --model .aura-local/models/bk-sdm-tiny --variants 2
python aura.py reel direct ../firefly-art/library.json ../firefly-cut.json --voice ../firefly-voice --media ../firefly-art
python aura.py reel check ../firefly-cut.json --voice ../firefly-voice --media ../firefly-art
python aura.py reel still ../firefly-cut.json ../firefly-proof.jpg --voice ../firefly-voice --media ../firefly-art
```

### Keep a subject consistent across local illustrations

For the same voice and workflow above, replace the illustration step with

```sh
python aura.py reel illustrate examples/fireflies-continuity.json ../firefly-art --voice ../firefly-voice --model .aura-local/models/bk-sdm-tiny --variants 3
```

Use a fresh output folder. Set `continuity` globally or per direction to a key in `subjects`. Each profile needs a visual `identity` and can include `anatomy` and `avoid` text. The local model path requires the vision scorer even for one variant. It ranks candidates against the shot and subject, then compares later shots to the first accepted image in that group using image similarity and colour. Review the scores, exclusions and images in the output. A poor first image can bias a whole sequence. These heuristics cannot verify anatomy.

The example generates forest backgrounds. Its optional `firefly_views` selects a hand-authored animated beetle illustration by cue number. Only illustrated shots support the overlay. Its leg and antenna counts come from a fixed rig. Other subjects require their own structural controls or visual review. The glow and flash timing are illustrative.
