# 3D workbench · GPU cooling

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

- The four visual keys are gpu-open, gpu-die, gpu-pipes and gpu-flow. These shots use an internal animated camera. The timeline holds the outer 2D canvas steady. Both veriova and biz-blitz use the same mesh and have separate caption accents and voice profiles.
- Each claim can include a captions array of short Roman Hindi groups. The renderer estimates word highlights by length within the recorded cue. Check sync by ear. The direct_question flag on the opening claim omits the standard introduction.
- To reframe a silent cut, copy the scene timeline.json outside the project and run `python aura.py render COPY.json NEW.mp4`. No geometry cache needs to be copied. Re-run production for a new voice or mix.
- bench_mesh.py builds the indexed groups of triangles for the room, PCB, base, pipes, fins, fan cover, rotors and screws. bench_shader.py contains the shadow, surface and ink passes. workbench.py rigs and moves these groups, adds captions and places sound cues. To explain a new physical device, author its geometry and motions. Changing a topic string alone cannot make a new device.
- Run `python -m unittest test_workbench` for geometry, camera, assembly, sound and script checks. Rendering the real example is the separate graphics driver test. Inspect frames.jpg, the decoded MP4 and the QA record before approving any channel export.
