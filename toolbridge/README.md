# AURA external tools

This catalogue covers the 25 names supplied by the owner and one additional Ghost Editor candidate. The [reference index](../references/index.md) contains observations from 16 links. It is incomplete. Reel numbers identify the origin of a name. They do not authenticate the uploader, imply endorsement or establish that a particular repository was shown. Blueprint, Clipwing Real SFX and Ghost Editor are best matches. Confirm the exact source before adopting their full workflows.

## Installation

Use a trusted checkout, Python 3.11 with AURA's existing requirements-lab.txt, Git, Node 20+, npm, FFmpeg and Blender. From the repo root choose a minimal motion setup or the broader optional install.

```sh
python toolbridge/setup.py motion
python toolbridge/setup.py all --runtime
python aura.py tools list
python -m unittest test_studio_tools -v
```

Motion installs three pinned npm packages with scripts disabled and fetches Rigby2D source. The broader option also caches selected upstream source trees at the revisions in [registry.json](registry.json), adds PSD dependencies and installs the Python wheels in .aura-local/physics. This includes MCP 1.x for Blender in isolation. Its dependencies do not replace AURA's own environment. The setup needs network access. Already present source trees must match their pins. Preserve any modified checkout before retrying. Large trained weights, Adobe products, accounts, startup hooks and live MCP servers are excluded. No upstream source or assets are committed to this branch.

## What was exercised

Run these from the checkout with new destination filenames. Never use untrusted projects. Search terms below are public and sent only with the online flag.

```sh
python aura.py tools rig toolbridge/wave.json
python aura.py tools motion renders/hello.mp4
python aura.py tools autorig inbox/actor.psd renders/actor.rigby
python aura.py tools rig renders/actor.rigby
python aura.py tools cuts inbox/dialogue.wav
python aura.py tools sfx "a footstep on gravel" renders/gravel.wav
python aura.py tools click renders/click.wav
python aura.py tools search polyhaven snow --online
python aura.py tools search openverse thunder --online
python aura.py tools mcp-check
python aura.py tools projection
python aura.py tools door renders/door.glb
python aura.py tools model renders/door.glb
python aura.py tools physics renders/ball.vsim
```

- The silent cartoon uses Rigby2D's JS runtime for world-space arm motion, Rapier for the ball, Three.js for perspective, Theatre core for camera properties, Pillow for original drawing and FFmpeg for MP4. The robot is a calibration example. The PSD test used an independent synthetic six-layer fixture and produced 16 bones. For speech, supply original mouth drawings and a voice track, then follow the [lip-sync guide](https://rigby2d.com/docs/lip-sync.html). No lip-sync, desktop GPU export or Theatre Studio UI was tested.
- Ghost Editor's local autocut produced a proposed cut list for Hindi speech. Review breathing and meaningful pauses before editing. No global skill, external generation or complete upstream editor was installed. Earshot ran from the isolated checkout. Clipwing's bundled CC0 UI double-click was converted with FFmpeg. No automatic downloads from sound catalogues.
- Poly Haven returned snow results and Openverse returned CC0 thunder candidates. Review creator, work, source and licence before use. No arbitrary media was fetched.
- Blender MCP passed import with telemetry disabled. There is no live bridge to Blender. Blender Anything projected two points. Blueprint built a doorway and Blender reimported its 3 meshes. Physika baked 36 frames with a falling sphere and floor. These checks cover small operations.
- For Humanoit, MapAnything, Hunyuan3D and UniRig, the shared GLB inspector accepts self-contained binary files. Only the doorway fixture was tested. These four native generation workflows remain untested. Review weight licences, CUDA and dependencies independently. The [Hunyuan3D 2 README](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) quotes 6 GB for shape and 16 GB for combined shape and texture. The local 8 GB laptop is below the latter target.
- The six Motionsfly products are commercial options. Alternatives are suggestions with different feature sets. They do not provide the vendor's plugin or assets.

## Source and licensing ledger

Tool code, hosted services, models and downloaded assets may carry different terms. Check each pinned revision before redistribution. The Blender MCP checkout uses GPL-3.0-or-later. Older MIT references cover versions through 2.3.4.

| Tool | Reel | Purpose | Licence or restriction | Scope in this checkout |
|---|---|---|---|---|
| [HyperFrames](https://github.com/heygen-com/hyperframes) | 10 | HTML motion graphics | Apache-2.0 | CLI installed, film adapter in separate Claude checkout |
| [Three.js](https://github.com/mrdoob/three.js) | 14 | Perspective camera and 3D scenes | MIT | motion demo projection |
| [Theatre.js](https://github.com/theatre-js/theatre) | 10 | Animation controls | Core Apache-2.0, Studio AGPL-3.0 | motion demo core camera controls only |
| [Rapier](https://github.com/dimforge/rapier.js) | 10 | Rigid-body simulation | Apache-2.0 | motion demo physics |
| [Rigby2D](https://github.com/jaisurya-dev-art/rigby2d/tree/bca60e9c754743e4ac52bd09d45edf43af92cab9) | 15 | 2D skeletal animation, PSD rigging and lip sync | MIT OR Apache-2.0 | PSD autorig, validate, inspect, bone sampling. Desktop and lip sync untested |
| [Blender](https://www.blender.org/about/license/) | 6 | CGI and compositing | GPL-2.0-or-later, module exceptions | existing Blender workflows |
| [Blender MCP](https://github.com/ahujasid/blender-mcp/tree/ed60f22a78d1a30e57178622092dcb6bda0fa9e6) | 6 | External Blender control | GPL-3.0-or-later since 2.4.0, legacy MIT through 2.3.4 | Import checked, live server and addon disabled |
| [Blender Anything](https://github.com/TiElixir/blender-anything/tree/6b7f37916a9d6ca59ec1fb385ed9f99f24a19459) | 11 | Reconstruct measured scenes from footage | MIT | Camera projection only, full scene solve pending |
| [MapAnything](https://github.com/facebookresearch/map-anything/tree/b9e220cd778b8559e8a868a553bc6890e684ae94) | 6 | Multi-view 3D reconstruction | Code Apache-2.0, use facebook/map-anything-apache for Apache weights | source only, model and GPU test pending |
| [Hunyuan3D 2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/tree/f8db63096c8282cb27354314d896feba5ba6ff8a) | 6 | Generate textured 3D objects | Tencent Hunyuan Community, territory excludes EU, UK, South Korea. Check version and use terms | source only, no weights. Country and licence review needed |
| [Poly Haven](https://polyhaven.com/our-api) | 6 | HDRIs, materials and models | CC0 assets, separate API conditions and attribution | public metadata search |
| [Blueprint](https://github.com/Nyxera0x/blueprint/tree/2d3463e42de902bef64157fdfb0dc1d09790b740) | 11 | Floor plans to Blender architecture | MIT | Candidate, Blender doorway construction only |
| [Humanoit](https://github.com/azakhary/humanoit/tree/36021fae83065b0112b2a4b4ccc165bb79826857) | 11 | Character sculpting, hair, garments | MIT code, see LICENSES.md for assets | Source only, GLB import path available. Editor build pending |
| [Physika](https://github.com/voyager-so/physika/tree/fd5196690951ca2f7f37dbda4e9d7b92daf68116) | 11 | Destruction and rigid bodies | Engine MIT OR Apache-2.0, Blender add-on GPL | Standalone CPU test bake, Blender add-on disabled |
| [UniRig](https://github.com/VAST-AI-Research/UniRig/tree/6793c6640ff01c8fb389f3993434124bb43d2933) | 16 | Skeleton prediction and skinning | MIT code, check weights separately | Source only, CUDA dependencies and weights pending |
| [Openverse](https://docs.openverse.org/api/reference/made_with_ov.html) | 5 | Find sound effects metadata | Verify each work and creator. Query CC0 only | online search, no automatic media downloads |
| [Earshot](https://github.com/Leonxlnx/earshot/tree/613c86743cc912c1dbbbf7a8c54ac472184b5b05) | 5 | Generate local nonmusical effects | MIT | isolated WAV generation |
| [Real SFX](https://github.com/Clipwing/skills/tree/edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e) | 5 | Place recorded sound effects | Skill README states MIT scripts, CC0 uisfx sounds. Verify other recordings separately | Candidate, bundled UI double-click conversion only |
| [MotionKit](https://motionsfly.com/motionkit/) | 13 | Motion presets | Proprietary Motionsfly, paid plugin and compatible host required | licence required. Local alternative: AURA motion |
| [CaptionKit](https://motionsfly.com/motionkit/) | 13 | Automatic captions | Proprietary Motionsfly, paid plugin and compatible host required | licence required. Local alternative: Whisper + subtitles |
| [OrbitKit](https://motionsfly.com/motionkit/) | 13 | Radial shortcut menu for editing actions | Proprietary Motionsfly, paid plugin and compatible host required | licence required. Partial alternative: Blender pie menus |
| [Kinetype](https://motionsfly.com/motionkit/) | 13 | Kinetic text | Proprietary Motionsfly, paid plugin and compatible host required | licence required. Local alternative: HyperFrames type |
| [TitleKit](https://motionsfly.com/motionkit/) | 13 | Title presets | Proprietary Motionsfly, paid plugin and compatible host required | licence required. Local alternative: AURA editorial |
| [SoundKit](https://motionsfly.com/motionkit/) | 13 | Sound effects | Proprietary Motionsfly, paid plugin and compatible host required | licence required. Local alternative: Earshot |
| [FFmpeg](https://www.ffmpeg.org/legal.html) | 10 | Media processing | LGPL-2.1+ or GPL depending on build | existing encode and mux workflows |
| [Ghost Editor](https://github.com/kurbaitaev/ghost-editor/tree/daff16f62155f4d21877700dcc69c5b0bfb5a48f) | extra | Speech pause trimming and edit planning | MIT, external assets separate | local autocut only, upstream Windows port experimental |
