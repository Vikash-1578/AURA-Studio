# AI Geometry Engine and Advanced Environment Composer

Start with a script, one visual beat per line. Render one frame first. Use new directories for each run. See [Factory](FACTORY.md) for prerequisites and [Designer](DESIGNER.md) for the local inference setup.

```sh
python aura.py factory examples/sets.txt .aura-local/scenes --mode preview
python aura.py factory examples/workshop.txt .aura-local/shop --mode preview
python aura.py factory examples/gallery.txt .aura-local/gallery --designer qwen2.5-coder:1.5b --compose --mode preview
python aura.py factory .aura-local/gallery/designed.json .aura-local/replay --mode movie
```

The first two commands use local recipes only. The third sends each line without an explicit environment to the local Ollama service. It selects materials, structure, furnishings and lighting from a constrained vocabulary for an interior. The geometry engine constructs the actual set. Unknown subjects can also invoke the object designer. Use --compose only for new interiors. It overrides automatic setting cues. Replaying designed.json needs the same repository recipes but no language model. Keep plates, videos and weights outside Git.

## Direct the scene

Use scene.environment on a script row or reviewed production claim. Study, lab and garden are detected from Hindi or English keywords. The built-in keys are lowercase. For reusable custom sets, add a small JSON file in environment-library with unique pipe-separated aliases and dressing. See the workshop example. For one-off sets use environment custom and explicit dressing. Place the top of the support surface at Z=0. The camera looks from negative Y. Leave the center clear. Use physically plausible proportions in common units.

Composed sets allow a main model and up to three supporting models in cast, each a list of parts. Built-in objects count toward the same four-subject cap. The renderer measures mesh bounds, grounds the subjects and spaces them with a shared scale. Composed scenes use stationary subjects and camera motion (push, orbit, crane or hold). Mesh bounds cover the starting pose. They do not certify animated clearance, contact with decorative props, or scientific scale. Review the near, middle and final frames.

## Shape grammar

Use tube for a smooth capped curve, with path of 2–32 XYZ points and radius 0.001–0.5. Supply material or color. Do not supply at, rotation or size for a tube. For linear arrays, add repeat with count 2–48 and a nonzero XYZ step. Each expanded model or dressing may contain up to 96 parts. No embedded code, external assets or file paths are needed.

```json
{"form":"tube","material":"copper","radius":0.06,
 "path":[[-2,3,0],[-2,3,2],[-1.8,3,2.2],[2,3,2.2]],
 "repeat":{"count":3,"step":[0,0.2,0]}}
```

## Limits

These are illustrative sets. The local planner cannot reconstruct arbitrary places from prose, determine true dimensions or guarantee photographic realism. Validate the subject list, implied location, shadows, reflections and any factual claims. For omitted subjects or an unsuitable generated scene, have the host AI supply an explicit scene with custom models and dressing, or use approved media. Never present a procedural reconstruction as archival evidence.
