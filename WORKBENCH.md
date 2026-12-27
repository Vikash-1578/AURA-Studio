# 3D workbench · GPU cooling

## Ray-traced product film

For the more realistic version install Blender with Cycles on PATH alongside the existing AURA render environment. Tested on Blender 5.3 and an RTX 5050 Laptop GPU using OptiX. Use the original ungraded four-shot timeline and the matching approved MP4 from the example below.

```powershell
python render_product.py timeline.json preview.mp4 product.mp4 --samples 10
python render_product.py timeline.json preview.mp4 clean.mp4 --samples 10 --clean
python render_product.py timeline.json preview.mp4 workshop.mp4 --set workshop --samples 10
```

Each command renders the 3D shots from scratch in a temporary folder next to the destination. Use a fresh output path. Add --clean to omit captions. All variants reuse the original local AAC track. The source must match the same script and edit. Duration and frame count are checked automatically. The tool cannot verify voice content from duration.

The default --set slate keeps the original plain table. Choose --set workshop for a precision screwdriver, a shallow metal parts tray with fasteners and washers, a RAM module and a twelve-bit holder. These are stationary 3D models. Their perspective and reflections change with the camera. Each builder in bench_props.py works in local coordinates with its base at zero. LAYOUT supplies placement and rotation independently. To use these objects in a new scene, reuse the builders, adapt the placement to the new subject, and check clearance and framing again. The example's camera and disassembly tracks are specific to a graphics card.

The product stage uses Blender Python and BMesh for bevels, normals and grouped moving parts. The shared bench_rig.py camera and motion tracks keep the narration aligned. Cycles traces five rectangular lights against materials with distinct roughness, colour and metallic response. The macro camera adds optical defocus and motion blur. AgX manages highlights. The frame sequence is denoised, composited with optional word highlights in Pillow, then encoded with FFmpeg.

This is a stylised teardown of an original device on a slate surface. No thermal simulation or air streaks are included in the product version. The copper plate and fins illustrate the heat path. The assembly is not a dimensioned hardware model. The procedural geometry stays in version control. The generated image sequence, voice files and movies stay outside it.

## Fast illustrated version

This example uses an original unbranded twin-fan assembly. The [visual reference](https://www.youtube.com/shorts/1IHqc7eAKzs) informed the illustrated workshop, component separation and word highlights. All geometry, camera paths and shaders are generated locally. The example explains one air-cooled design. The heat colours and air streaks are schematic. They are not measured temperatures or a fluid simulation.

## Reproduce the edit

Use the existing AURA voice environment with local Kokoro model and voices, Python 3.11, FFmpeg and FFprobe on PATH. Add the optional workbench packages to that environment. The renderer requires a standalone OpenGL 3.3 context. Windows with an RTX 5050 Laptop GPU was used for the checked render. No Blender or external model assets are needed for this scene.

```powershell
python -m pip install -r requirements-workbench.txt
python -c "import workbench; print(workbench.studio().ctx.info['GL_RENDERER'])"
python aura.py new cool01 veriova "How a graphics card cools down"
python aura.py plan cool01
python aura.py produce cool01 examples/desk/gpu.json --until research
python aura.py produce cool01 examples/desk/gpu.json --review examples/desk/gpu-review.json --until script
python aura.py produce cool01 examples/desk/gpu.json
```

Review the ledger, then script.md and the cue directions at each stop. The last command prints the MP4 path. Supply a fresh ID for changed input. Generated stages are immutable. See [the desk workflow](SCRIPT_DESK.md) for review and revision rules. The example cites [MSI](https://www.msi.com/Graphics-Card/GeForce-RTX-4080-16GB-GAMING-TRIO) and [ASUS](https://rog.asus.com/us/articles/gaming-graphics-cards/asus-geforce-rtx-3060-graphics-cards-make-a-triple-threat-with-rog-strix-tuf-gaming-and-dual/) for thermal transfer and airflow. Read full sources when adapting the claims.

## Reuse

### Choose the finish

The default `"finish": "toon"` keeps the outlined version. Set `"finish": "studio"` on an individual GPU claim in a copy of examples/desk/gpu.json beside its snapshots. Use a fresh project ID for production. The same option works on a bench layer in a copied timeline for silent rerenders. It changes geometry and lighting, leaving camera and voice timing alone. The GPU stores one mesh per finish on demand.

Studio adds pitched blades, small board components, surface grain, directional highlights and a depth-based pass for contact shading and background softness. The reflections are approximated with procedural lights. There is no ray tracing. Heat colours and airflow remain educational overlays.

### Toolchain for this example

| Stage | Tools | Purpose |
| --- | --- | --- |
| Evidence and script | fieldwork, script_desk, host AI | Match source passages and require a reviewed decision. Carry camera, visual, performance and caption instructions per line. |
| Mesh and motion | Python, NumPy, bench_mesh, workbench | Build the room and parts from triangles, then transform each group and project it through four camera moves. |
| Rendering | ModernGL, OpenGL 3.3, GLSL, bench_shader | Draw shadow map, geometry, surface, normal and distance buffers. Apply edges, lighting and optional studio depth effects. |
| Graphics | Pillow | Draw schematic air streaks, downsample the 1440 by 2560 render and draw Roman Hindi word highlights. |
| Speech | Kokoro ONNX, direction, voice_edit | Generate hm_psi Hindi at 24 kHz, level cues, apply tempo, pauses, EQ and compression. |
| Sound | sound_design, NumPy | Synthesize ratchet, impact, fan and sweep effects. Mix to stereo with speech ducking. |
| Delivery | FFmpeg, FFprobe | Encode H.264 and AAC, inspect streams, duration and loudness. For picture-only revisions, copy the original AAC stream without resynthesis. |

### Shot choices

- The four visual keys are gpu-open, gpu-die, gpu-pipes and gpu-flow. These shots use an internal animated camera. The timeline holds the outer 2D canvas steady. Both veriova and biz-blitz use the same mesh and have separate caption accents and voice profiles.
- Each claim can include a captions array of short Roman Hindi groups. The renderer estimates word highlights by length within the recorded cue. Check sync by ear. The direct_question flag on the opening claim omits the standard introduction.
- To reframe a silent cut, copy the scene timeline.json outside the project and run `python aura.py render COPY.json NEW.mp4`. No geometry cache needs to be copied. Re-run production for a new voice or mix.
- bench_mesh.py builds the indexed groups of triangles for the room, PCB, base, pipes, fins, fan cover, rotors and screws. bench_shader.py contains the shadow, surface and ink passes. workbench.py rigs and moves these groups, adds captions and places sound cues. To explain a new physical device, author its geometry and motions. Changing a topic string alone cannot make a new device.
- Run `python -m unittest test_workbench` for geometry, camera, assembly, sound and script checks. Rendering the real example is the separate graphics driver test. Inspect frames.jpg, the decoded MP4 and the QA record before approving any channel export.
