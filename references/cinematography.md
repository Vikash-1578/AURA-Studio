# Cinematic production notes

What the renderer's defaults are based on, and what the numbers in `cinema.py`,
`inspection.py`, `mapping.py` and `plates.py` mean. Everything here is a working note
for this repository, not a film school. Sources are named where a figure came from one;
measurements are from this machine and are repeatable with the commands given.

## Camera movement

A dolly is not a zoom. On a dolly the lens travels, so near objects pass faster than far
ones and the viewer reads depth; a zoom scales everything together and, without that
parallax, "reads flat and mechanical"
([Dolly shot, flashboards.yaroflasher.com](https://flashboards.yaroflasher.com/learn/camera-movement/dolly-shot/)).
The same page gives the working figure for a slow push: roughly one to three feet over
six to ten seconds, eased at both ends, because "an abrupt start or stop looks like a
mistake". Lens choice changes how much the move reads: 18–35 mm exaggerates it, 50–85 mm
compresses it and needs more travel. Teaching notes on push, pull and track agree that
movement should be motivated rather than decorative
([Bucknell practicum, lesson 9.2](https://practicumfall2018.blogs.bucknell.edu/lesson-9-2-push-pull-track/)),
and that over-used zooms are distracting
([Film and Media Studies guide](https://eac.libguides.com/c.php?g=723550&p=5311207)).

How that lands in `cinema.py`:

- `TRAVEL` scales a move to 6, 11 or 18 per cent of the frame. On a 720×1280 frame that
  is the same order as a one to three foot dolly on a normal lens.
- `ease_track` holds the first 18 per cent and the last 22 per cent of the shot still,
  so every move starts and stops softly.
- A shot whose layers all sit on one depth plane is refused. With one plane a push can
  only be a scale, which is the flat zoom the notes above warn about. Pass
  `flat_reason` to override it deliberately.

## 2.5D depth separation

The standard single-image workflow is: estimate a depth map, cut the picture into layers
along depth planes, place those layers on offset planes in 3D and move the camera; holes
revealed behind near layers have to be filled
([provos/parallax-maker](https://github.com/provos/parallax-maker),
[Blender Artists thread](https://blenderartists.org/t/2-5d-motion-parallax-from-single-image/602413)).

This repository already has the second half of that: `production.compose` gives every
layer a `depth`, and the camera track displaces each layer by `depth × camera` with a
per-layer zoom of `1 + depth × (zoom − 1)`. So a scene description only has to separate
its layers in depth to get real parallax. `cinema.depths` assigns a far-to-near ramp when
a description does not state depths itself. There is no depth estimator here and no
inpainting: occlusion holes are avoided by composing from separate plates and procedural
layers rather than by cutting up one photograph.

## Plates and caching

`plates.py` plays a rendered PNG sequence as a layer. A 3D set is rendered once by
Blender into a plate folder beside the timeline; re-cutting, retyping or regrading then
costs no render time, and one shot can be rebuilt without touching the others. Frames are
cached in memory per process and the cache is cleared at the start of every render so a
re-rendered plate is never served stale. `fill` scales a plate to cover the frame, so a
draft plate at 216×384 and a final at 432×768 drop into the same timeline.

## Geographic maps

`mapping.py` plots real coordinates on a local equirectangular projection with a cosine
correction on longitude. That is faithful over tens of kilometres and wrong at
continental scale, which is why `span_km` is capped at 400. The scale bar is a
great-circle (haversine) distance, so it stays correct even though the projection is
simple. Relief is decorative noise and is labelled as schematic in the drawn note; it is
not elevation data. Route reveal is by arc length, so the line grows at a steady speed
regardless of how the points are spaced.

## Typography

Readability is checked two ways in `inspection.py`: cap height against frame height
(2.2 per cent minimum, which is about 28 px on a 1280-high frame) and a WCAG-style
contrast ratio of 4.5:1. The ratio is measured against the brightest band of picture
actually behind the words, not against the scene's background colour. That distinction
matters: measuring against the background colour passed white type sitting on bright
snow at a true ratio of 1.1. `motion.scrim` is the fix, a soft dark band under the type.

## Sound

Narration timing is verified against the mix rather than assumed: `_sync` compares the
planned line starts in the score with the measured starts in the mix report and flags
drift over 40 ms. Loudness and peak targets for the master live in `sound_design.py`
(−16 LUFS, −1.5 dBTP ceiling) and for isolated narration in `voice_edit.py` (−18 LUFS,
−2 dBTP).

## What is measured, and what is not

`inspection.py` tags every check `measured`, `heuristic` or `human`. Measured checks are
arithmetic on the composed frames or on recorded times. Heuristic checks are rules that
are often right. Human checks are the ones no measurement can stand in for: whether a
picture earns its line, whether a reconstruction is responsible, whether the sequence is
any good. A sequence with no review flags has not been judged, only measured.
