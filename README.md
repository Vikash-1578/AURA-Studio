# AURA Studio • v0.1
**Personal production workspace | Local CLI | ₹0 additional spend by default**

[Master Blueprint](MASTER_BLUEPRINT.md) · [Operator instructions](AGENTS.md) · [16 reference notes](references/index.md)

## Start here

Folder ko apne AI assistant mein kholo. Use bolo **“AGENTS.md padho, doctor chalao, aur active projects dikhao. Agar koi project nahi hai toh mere brief ka wait karo.”** A file-capable client needs local command access. No API keys, account connections or package installs are required by this CLI.

Use Python 3.10+ on a local filesystem (Windows rename or POSIX hard links). Use python3 where appropriate. Run from this folder. FFmpeg and FFprobe are optional for a temporary one-second media test.

~~~sh
python aura.py doctor
python aura.py list
python test_aura.py
~~~

## Example handoff

These commands create a REAL local example project. Use a fresh ID for each new production.

~~~sh
python aura.py new surat-01 biz-blitz "Surat diamond trade, 60 seconds, Hinglish"
python aura.py resume surat-01
python aura.py save surat-01 --rev 0 --done "Brief captured" --next "Verify trade figures and year" --decision "Use a product close-up"
python aura.py resume surat-01
~~~

A new assistant can read current.next, current.revision, the channel profile and three recent entries. Pass the current revision on every save. Optional fields include --evidence and --blocker. Entries are owner or agent reports, never automatic proof. Older entries remain under projects/ID.aura/checkpoints/. If a save conflicts, resume and reconcile first. Preserve the full project folder when changing machines. Copy private footage separately with permission. Back up projects before migration. Avoid simultaneous writers and cloud-synced active folders.

## Release boundary

Working now — environment inventory, optional local encode/decode smoke test, project creation, two channel profiles, save/list/resume across processes, stale-write rejection and common AI instructions. The doctor checks command discovery. Only FFmpeg and FFprobe receive a functional probe. GPU and RAM are unmeasured.

Planned — automatic installers, full hardware benchmarks, model routing, MCP server, dashboard, content generation, learning, audio analysis, editor, publishing and desktop application. The roadmap lives in the blueprint. No real AI client interoperability or end-to-end production claim is made. The starter includes no downloaded reels or private projects.


## Skill discovery

Run `python aura.py skills` to list local packages or `python aura.py skills "resume"` to find the handoff guide. Search matches every query word across the ID and description, ignoring case. Each skills/ID folder needs skill.json with id and description, plus SKILL.md. Discovery never executes skills. The first guide uses the core CLI and its tests. The full training package format remains on the roadmap.

Run all tests with `python -m unittest discover -v`.
## Local memory

Resume returns five independent memory scopes. Each shows up to five newest active keys, total matches and a revision. Search older keys with --query. Search matches every word across key and note, ignoring case. It leaves project history unchanged.

| Scope | Visible to | Example |
|---|---|---|
| project | One project | Shorten shot 4 |
| channel | Projects of the same channel | Approved recurring type style |
| core | All projects | Studio workflow conventions |
| personal | All projects | Owner-approved global preferences |
| experience | All projects | Reusable technical lessons without private details |

Example for the surat-01 project above with an empty project memory. Replace the example note and source with real observations.

~~~sh
python aura.py resume surat-01
python aura.py remember surat-01 project opening --rev 0 --note "Test the ship close-up" --source "Storyboard draft 1"
python aura.py resume surat-01 --query ship
python aura.py remember surat-01 project opening --rev 1 --retire --source "Draft superseded"
~~~

Use memory.project.revision for this example, independent of current.revision. Reuse a key with a new note to replace its active value. Retirement hides a key while preserving history. Concurrent saves at an old revision fail. Notes are limited to 600 characters and sources to 200. Keep secrets out. Memory cannot change permissions, spending or publishing controls.

Project notes travel with the project folder. Other scopes live in .aura-local/ at the repository root. Both locations are plaintext and Git-ignored. A fresh clone starts without them. Transfer both privately for continuity on a new computer. Anyone with local filesystem access can read them. Scopes filter retrieval and do not enforce access control.
