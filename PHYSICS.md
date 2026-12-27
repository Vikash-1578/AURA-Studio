# Physics and cinematic lighting

Use the existing factory or a reviewed claim's scene. The local Blender renderer generates fresh 3D frames at 30 fps. No downloads or simulation bakes are required. Use a new folder each run.

```sh
python aura.py factory examples/physics.txt .aura-local/physics --mode movie
python aura.py factory examples/lighting.txt .aura-local/looks --mode preview
```

Keywords in Hindi, Hinglish or English select effects. Standalone cues stage a firepit, incense study or sea. On an existing subject, inspect the source position and waterline. Smoke can originate at a subject's top or mug surface. Add an explicit source for chimneys, side vents or other emitters. An empty effects list disables keyword effects.

```json
[{"text":"Smoke above the tent at night", "seconds":2, "scene":{
  "effects":["fire","smoke"], "rig":"moon", "wind":0.3,
  "source_xyz":[1.35,-1.35,0.05], "intensity":0.75, "camera":"hold"
}}]
```

- Choose soft, moon, amber, cool, noir, storm or original. Storm includes brief bright flashes. Review before sharing or choose cool for steady illumination.
- Wind ranges from -1 to 1. Intensity ranges from 0.25 to 2. Source coordinates use world XYZ for smoke and fire. Water uses a horizontal surface at a fixed height.
- Water uses 14 dispersive gravity waves on a moving mesh with reflective and transmissive shading. It does not simulate breaking waves, container filling or object displacement.
- Fire and smoke use animated volumetric noise. Sparks use drag-limited trajectories. Fire lighting flickers over nearby surfaces. This is cinematic approximation without combustion, obstacle interaction or a fluid solver.
- Keywords do not understand every context or negation. Review the plan before committing to long renders. Inspect actual motion and highlights in the exported MP4. Keep all render outputs local. A standalone factory movie is silent. For narration follow SCRIPT_DESK.md.
