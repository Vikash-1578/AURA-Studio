# 3D Asset Factory and Environment Library

Use a new output directory each time. Planning is offline. Rendering needs Blender on PATH (tested with 5.3), Pillow and AURA's normal production dependencies including FFmpeg. No paid API or model download. The local PNG sequence can be large.

```sh
python aura.py factory examples/factory.txt .aura-local/my-plan
python aura.py factory examples/observatory.json .aura-local/my-still --mode preview
python aura.py factory examples/factory.txt .aura-local/my-film --mode movie
```

Text input has one shot per nonempty line (default 2.5 seconds). JSON accepts 1–30 rows with text, optional seconds (0.5–60), and optional scene. Plan writes plan.json including missing lines. Preview renders one frame per shot, so motion checks there are inconclusive. Movie renders real geometry, then composites the plates into a silent 720×1280 30 fps preview.mp4. Inspect the frames, timing, relevance and scale before any final use.

## Direct a shot

```json
[{"text":"The truck waits outside the warehouse.", "seconds":3,
  "scene":{"objects":["warehouse","truck"],"place":"depot","light":"day","camera":"crane"}}]
```

- The first object is the main subject. Up to three supporting objects are placed at fixed offsets. Sizes are illustrative. Built-ins include lighthouse, cabin, tent, pine, turbine, rocket, castle, warehouse, truck, parcel, bottle and can.
- Choose coast, forest, snow, desert, depot or studio. Each builds its own ground, background and props. Lighting accepts day, sunset or night. Camera accepts orbit, push, crane or hold. Motion accepts still, turn or rise. Consecutive matching subjects can inherit time and setting.
- Matching uses vocabulary in asset_factory.py. It cannot infer arbitrary concepts, negation or exact spatial instructions. Review recognized subjects too. A missing line blocks rendering until resolved. Use licensed media for subjects the geometry cannot represent faithfully.

## Teach a new object or set

Copy [the observatory](factory-library/observatory.json) under a new name in factory-library/. Use unique pipe-separated aliases. The first matching file in filename order supplies defaults. Explicit scene fields override those defaults. Explicit objects or model bypass automatic library lookup. A recipe can also combine built-in objects with custom dressing, place and light. For a one-off shot put the recipe directly in scene without aliases.

Each model or dressing contains 1–96 primitives. Use box, cylinder, cone, sphere, ring or [lathe](DESIGNER.md). Each part specifies at and size as XYZ triples, color as six hex digits or a named material, optional rotation in XYZ degrees and optional boolean metal. Z points up, the camera starts toward negative Y. Model geometry is centered, grounded and uniformly scaled. Dressing stays in world coordinates. Use small positive sizes up to 12, positions from -12 to 12 and angles within ±360 degrees. No executable expressions. Keep recipes below 64 KiB.

## Production

For narrated work use the normal research, fact-check, script and production path. Attach scene to the reviewed claim or let a recognized line select the recipe. Explicit visual or media takes priority over automatic matching. Do not combine them with scene. The script stage records picture and voice direction. The scene stage takes duration from the timed voice board. Generated sets are illustrations, never archival evidence. Only source files and small recipes belong in Git.
