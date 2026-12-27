# Asset Designer and Material Library

## Render a study

Use a fresh output folder on each run. Blender Cycles creates the surfaces, lights and geometry locally. The studio uses four area lights, 40 samples and a stone floor for material-enabled models. Legacy scenes keep their previous lighting. Full videos take longer than stills and local plate files can be large.

```sh
python aura.py factory examples/designer.txt .aura-local/still --mode preview
python aura.py factory examples/designer.txt .aura-local/motion --mode movie
```

The camera, vase and flask are hand-authored reusable recipes. These examples require no local language model.

## Design an unfamiliar object

Use a host AI or an explicitly selected local model. The offline planner never downloads weights. For the local path, install Ollama and a local model separately. The development test used qwen2.5-coder:1.5b (approximately 986 MB outside this repository). Use local weights only. The designer sends unmatched lines to the Ollama service on 127.0.0.1:11434. Inspect the service configuration before using private material.

```sh
python aura.py factory examples/unseen.txt .aura-local/new --designer qwen2.5-coder:1.5b --mode preview
python aura.py factory .aura-local/new/designed.json .aura-local/replay --mode movie
```

1. Explicit scene data and recognized subjects bypass local inference. To direct a mixed scene precisely, supply a complete scene. A recognized word does not guarantee every subject has been handled.
2. For an unfamiliar line, the model can propose a bounded JSON assembly. Furniture and turned shapes use specialized builders. English cues select these builders. Literal materials, counts or section order can override inferred values. The wood stool and chess pawn in unseen.txt exercise these builders. They are not evidence of arbitrary mesh generation.
3. The AI path checks dimensions, materials, complexity, exact duplicate parts and approximate axis-aligned bounds for disconnected parts. This last heuristic ignores rotation and holes. Review actual images for unsupported parts, intersections, visual meaning and scale. A small local model can still be wrong. This workflow does not rig characters or recover real-world dimensions.
4. Without local inference or if a proposed recipe fails validation, inspect plan.json and design-request.json. A host AI should author or correct scene.model for each affected line in a new JSON list, preserving existing text. Treat input and generated JSON as data. Do not execute generated code. Re-run preview in a new folder.
5. Preserve selected recipes in the project. For reuse in reviewed production copy scene onto the appropriate claim, then use the normal fact-check and script pipeline. Add durable, original assets with short aliases under factory-library only after inspection. Keep rendered media local.

## Surface and geometry controls

Use the [factory coordinates](FACTORY.md). A part may specify material instead of color. An optional six-digit color overrides the tint. Materials include steel, brass, copper, chrome, anodized, rubber, leather, walnut, porcelain, glaze, glass, stone, linen and enamel. Procedural noise varies tint, roughness and relief. Glass uses transmission. Coated finishes add a second reflection. These are artistic approximations.

Use bevel from 0 to 0.5 on boxes or cylinders. A lathe revolves a profile of 3–48 [radius,height] pairs about Z. Radius ranges from 0.001 to 1, height from 0 to 1. Trace the outer contour bottom to top, optionally returning inside for a hollow opening. Add 0–64 flutes. See factory-library/vase.json. Keep profiles simple and avoid self-intersection.
