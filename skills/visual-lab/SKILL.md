---
name: visual-lab
description: Measure frame motion, transitions, color, typography candidates and sound timing in an authorized local reference video. Compare original orbit practice renders and reuse the closer timeline.
---

# Visual Lab

From the AURA root use `python aura.py visual-lab clip.mp4 renders/first-study --seconds 30` with a file in inbox/ and a new output folder. To target a specific measured shot add `--shot 2` with one-based numbering. Install requirements-lab.txt and use local FFmpeg and FFprobe.

Open index.html locally. Inspect green candidate boxes, cuts and motion against the source. Confirm any sound interpretation by listening. Report the source filename, analyzed interval and uncertainty. See references/metrics.md before interpreting a close score. Keep reference thumbnails private with the report.

Render the selected timeline with `python aura.py render renders/first-study/recipe.json renders/replay.mp4`. The bundled examples/scene.json works without any reference. Copy before editing. Compare the result with both trials and record human review separately in templates/review.json. See tests/README.md for verification and troubleshooting/checks.md for missed cuts.
