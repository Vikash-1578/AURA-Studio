---
name: documentary
description: Produce Veriova's Apollo 11 documentary with a credited archival still, lunar landing map, clearly labeled Blender reconstructions, Kokoro narration and original effects.
---

# Documentary

Read references/sources.md before preparing the brief. From the AURA root, check the two public assets with `python skills/documentary/scripts/assets.py`. This fetches missing NASA files into inbox/ and checks both hashes. For offline production use already verified files. Keep archive photographs distinct from CGI throughout the edit.

Use a fresh project ID with `python aura.py new footprint veriova "The experiment in a footprint"`. Inspect `python aura.py plan footprint` and run `python aura.py produce footprint examples/footprint.json`. For an interrupted run inspect resume and reuse the original ID and unchanged brief. The asset stage builds two Cycles scenes in isolated Blender processes. The scenes stage copies the images beside the timeline for local replay.

Inspect the printed preview path, frames.jpg and the review findings. Check the landing pin, photo credit, Hindi names and reconstruction labels. Use a copy of templates/review.json. See troubleshooting/checks.md for recovery. The scene work is an illustration of an experiment and does not establish the actual depth of an astronaut's footprint.
