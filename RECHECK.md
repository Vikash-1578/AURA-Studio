# Rechecking AURA on a new subject

Run from the checkout. Use a fresh output folder and project ID for each independent trial. Keep media, models, private drafts and renders out of Git.

## 1. Reproduce the checks

Use the README environment setup with Python, FFmpeg, FFprobe, Pillow, NumPy, OpenCV and the optional pinned MCP environment. For example on Windows with the project environment activated, run

```powershell
python -m pip install -r requirements-lab.txt -r requirements-mcp.txt
python -m unittest test_repairs -v
python -m unittest discover -v
python aura.py verify all
```

Check the logs for failures and skips. The MCP transport tests require mcp==1.30.0. Point your client at this environment. Native MCP 2.x support remains unverified. The CLI is independent. The lab keeps its tested OpenCV pin. A capability result of L3 means registered tests passed on this machine. Watch the actual video and check the claims separately.

## 2. Reproduce the Dyatlov preview

To work offline, point the commands below at a bundle you have already gathered and keep its brief.json path in place of renders/ural/brief.json. Skip gather for that bundle. To fetch a fresh copy, run

```sh
python aura.py gather examples/dyatlov.json renders/ural --online
```

The sample uses an editor-written Hindi script and three chosen Commons titles. No topic-specific drawing code is needed. Online content can change or become unavailable. Review the source passages, diagram, archival photo, route schematic, framing, attribution and licence terms before use.

```sh
python aura.py direct veriova renders/ural/brief.json renders/ural-board
python aura.py new ural-review veriova "Dyatlov Pass"
python aura.py plan ural-review
python aura.py produce ural-review renders/ural/brief.json --until storyboard
```

Check renders/ural-board/frames.jpg. With the local Hindi Kokoro model and production dependencies configured as in the README, run the following twice.

```sh
python aura.py produce ural-review renders/ural/brief.json
```

The second pass should report an empty executed list. Inspect the MP4 and QA review. This is a local review cut. No automatic distribution or paid service is involved.

## 3. Try an unseen subject

```sh
python aura.py story "रूपकुंड" renders/lake --online
```

Story retrieves an exact Hindi Wikipedia title or follows a linked Hindi article from an English title. It selects up to three introduction sentences, saves reference.txt and draft.json, and suggests images or a query. These are attributed excerpts from one source. Check dates and claims independently, rewrite for narration, preserve attribution and review each suggested image. An image listed on Wikipedia may be unavailable on Commons. An unmatched article or image requires a different title, query or local file.

Use the Dyatlov JSON as a template. Each beat needs text, a source key and a support passage of at least 12 characters. Gather compares case and whitespace-normalized passages against snapshots or supported public pages. For offline sources add a top-level snapshots mapping such as `{"case":"notes.txt"}` alongside the HTTPS source mapping. Keep simple filenames beside the input JSON. A local snapshot is operator supplied. Passage matching does not establish truth, authorship or whether the line follows from the passage. The two original offline example scripts have a narrow text and URL exception. Changing their claims or URLs requires gathering evidence again.

Choose one visual method per beat.

- Supply media.commons for an exact public file title or media.query for public search. Only provide public search terms. The online command sends source URLs and explicit search terms to their respective sites. Automatic search sets review_required. Inspect origin, credit, licence and scene relevance. Metadata can be wrong.
- Supply local media, for example `{"file":"shore.jpg","heading":"Lake shore","kind":"context","credit":"Your name","license":"Owned","origin":"Camera original","framing":"fit"}`. Use archive, context, illustration, map or reconstruction. Maps keep their full frame. Other shots default to fill. Use short Latin headings with the bundled layout and check font coverage. Local clips use the first 12 seconds at most, sampled at 15 fps and retimed to the shot with source audio omitted.
- Or put local media objects in a top-level library with tags arrays and omit media on corresponding beats. The unique highest substring score wins. Supply explicit media for ties, repeats or misses.
- Choose a supported visual preset explicitly for a diagram or symbolic insert. Unresolved implicit clock, lens, fork and echo choices block production.

Run gather on the edited draft into a fresh folder, then direct on the resulting brief.json. For a review-gated bundle, save a separate approved JSON beside the media with review_required set to false only after reviewing it. If narration or evidence changed, gather again from the edited input. The stored hashes catch accidental changes. They are not a signature or a substitute for editorial review.

## 4. Negative checks

- Change a source to https://example.org and expect rejection. Change a gathered narration line and expect an evidence mismatch. Alter a plate before fresh production and expect an integrity error.
- Try an unresolved subject with no assets. Expect a request for relevant media before voice rendering.
- With the Night Mail example rendered and copied to inbox/night-research.mp4, run `python aura.py analyze-video night-research.mp4`. Look for starts at 0, 4 and 7.5 seconds. The adaptive detector samples eight times per second. Similar motion, flashes and dissolves can still cause errors.
- Simulate missing MCP with `python -S aura_mcp.py`. Expect environment setup guidance. The offline NASA test simulates a network error and checks the original-file recovery message.
