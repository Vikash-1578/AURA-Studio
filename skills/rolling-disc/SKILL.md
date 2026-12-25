---
name: rolling-disc
description: Animate a solid disc and thin hoop rolling down a ramp without slipping.
---

Use the same radius, mass, slope and start time. Compare finish times in model seconds.

From the AURA checkout, render the approved example with
`python aura.py render skills/rolling-disc/examples/scene.json renders/rolling-disc.mp4`.
Create the output directory first. Copy the scene before changing timing or inputs.
Compare the decoded result with benchmarks/checks.json. See references/model.md for scope.
Run `python aura.py verify rolling-disc` after changes. Inspect the rendered shot before using it.
