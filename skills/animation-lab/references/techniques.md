# Tide plates

| Preset | Controls in source | Check |
|---|---|---|
| coast | Five paper profiles use fixed roughness seeds. Smooth travel increases by 39 pixels on each nearer layer. The lighthouse uses the third ridge's shift. | Look for sliding at the tower base and gaps at the sides. |
| type | Three staggered words form a glyph mask. A sine boundary reveals a second paper color. | Inspect the first, middle and last mask. The final text reads EBB & FLOW. |
| water | An inverse radial displacement field samples a concentric print. The center attenuates displacement for legibility. | Watch the central word and outer edge. This is an optical effect, not a fluid simulation. |
| swing | Each independent small-angle pendulum starts at 0.21 radians. The angular frequency is sqrt(9.81 / length). Rod lengths are in metres before screen projection. | Test length and period in model space. Projected weights can overlap. No collisions are modeled. |
| knot | A closed trefoil curve carries a facing-dependent color ramp and noise-driven bump. Three rectangular lights provide edge reflections. | Open the generated forms/Tide.blend in Blender. Check silhouettes and reflections across 72 frames. |

Use transition iris or tear with tear_in measured in frames. The incoming scene animates under the mask. The old frame is held until the reveal finishes. Changing a knot shot's frame count retimes the existing 72 frames by nearest sample.
