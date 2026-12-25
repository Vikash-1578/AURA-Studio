---
name: easing-curves
description: Compare linear, quintic and exponential easing curves over the same distance.
---

Keep endpoints and duration fixed. Inspect position at quarter time and at rest.

From the AURA checkout, render the approved example with
`python aura.py render skills/easing-curves/examples/scene.json renders/easing-curves.mp4`.
Create the output directory first. Copy the scene before changing timing or inputs.
Compare the decoded result with benchmarks/checks.json. See references/model.md for scope.
Run `python aura.py verify easing-curves` after changes. Inspect the rendered shot before using it.
