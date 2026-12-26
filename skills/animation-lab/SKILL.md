---
name: animation-lab
description: Render or adapt Tide animation studies for paper parallax, kinetic lettering, masks, refraction, pendulum waves and custom Blender materials in the AURA compositor.
---

# Animation Lab

Run `python aura.py animation-lab renders/tide` from the AURA checkout with a new destination. Use requirements-lab.txt, FFmpeg, FFprobe and Blender with Cycles. Add `--flat` for the four non-Blender plates.

Read references/techniques.md to choose a preset. For a standalone study, copy the relevant scene from examples/flat.json into a new timeline with the same schema and frame rate. The full version expects the generated forms/ directory beside the timeline. Never load outside Blender projects or scripts from an untrusted timeline.

Inspect frames.jpg, benchmark.json and the moving cuts. Compare against benchmarks/local.json as a local observation, not a universal target. Document review in a copy of templates/review.json. For a fresh export use `python aura.py render renders/tide/timeline.json renders/another-cut.mp4`. See tests/README.md for verification.
