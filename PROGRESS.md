# AURA Studio • Roadmap audit

28 December 2026 · Local evidence · [Constitution and exit tests](MASTER_BLUEPRINT.md#roadmap)

**8 of 12 exit tests met, 2 partial, 2 pending.** This is 67% by equal milestone count. A partial phase gets zero credit. The desktop editor and end-to-end automation can take substantially more work than individual early phases. The percentage cannot predict remaining effort, production quality or channel growth.

| Phase | Assessment | Evidence and next check |
|---|---|---|
| 0 Constitution | Met | [Blueprint](MASTER_BLUEPRINT.md) records budget, roles, authority, design decisions and open pilot selection. |
| 1 Foundation | Met | A clean export of commit 3f440ee ran doctor, new, save and resume offline in separate processes. Revision 1 retained the next action. [Transfer test](test_aura.py) also moves a project. |
| 2 CLI and MCP | Met | [Cross-session test](test_mcp.py) compares two MCP sessions with CLI state and rejects a stale write. Individual Claude and Gemini applications still need independent product testing. |
| 3 Skill registry | Met | [Skill discovery](test_skills.py) uses metadata. Run python aura.py skills animation-lab and python aura.py verify animation-lab separately. |
| 4 Learning | Met | [Visual Lab](skills/visual-lab/SKILL.md) compared two original renders against an authorized local clip and saved a reusable timeline. This is a constrained exercise. |
| 5 Visual production | Met | [Scene reuse](test_scene_cache.py) keeps finished scenes, 3D plates and voice takes. On 28 December one line of the five-scene eclipse film was reworded with real Kokoro speech: one scene and one take were rebuilt, the other four encoded scenes kept identical SHA-256 hashes, and the first film was untouched. A full build took 47 s and the revision 15 s on two CPU cores without a GPU. Blender reuse is tested with a stand-in renderer. Confirm it on a computer with Blender. |
| 6 Audio | Met | [Apollo pilot](examples/footprint.json) aligned Kokoro takes and effects. Measured final streams were both 26.233 s, with −16.08 LUFS and −2.37 dBTP. [Voice signal](test_voice_signal.py) now measures the dialogue stem and proves the recorded tempo, line levels and pauses reach the master; the same four tests fail on commit 6ff13c2, where the mix re-read flat raw lines. Delivery quality still needs a listening review. |
| 7 Inspection | Met | [Seeded voice error and retry](test_voice_qa.py) checks a corrected take and preserves the original. [Frozen clip test](test_animation_lab.py) rejects static output. The first Apollo date reading was ambiguous and the revised take was transcribed again. Human review remains necessary. |
| 8 Channels | Partial | Veriova Apollo and Biz Blitz unit economics previews use distinct treatments. Record owner review for both and resolve remaining pronunciation and edit notes. |
| 9 Growth | Pending | No measured retention experiment from channel analytics yet. Export comparable metrics for one controlled test. |
| 10 Benchmarks | Partial | [Local timing checks](skills/visual-lab/benchmarks/local.json) and [Tide](skills/animation-lab/benchmarks/local.json) exist. The ten named blueprint challenges still need complete evidence and regression runs. |
| 11 Desktop | Pending | A common editable desktop timeline, keyframe editor, comparison and export workflow has not shipped. |

## What the counts mean

The capability registry measures local regression tests. L3 means tested. L4 requires successful use and review, and L5 requires a reproducible comparison to a named baseline. The 35 department descriptions are responsibilities, not deployed autonomous agents. A registry entry may cover only a small part of a department.

The topic command adds online discovery and a constrained event-year comparison. It still needs reviewed evidence notes and narration. Open-ended fact checking, original script generation, audience growth, monetisation and the desktop editor remain substantial work. No footage has been published by this workflow.

## Next acceptance test

Repeat the one-line revision on a Blender film with `python aura.py revise`. Check that only the changed scene appears in sets.json, and record both render times. The two-dimensional version of this test passed on 28 December 2026.
