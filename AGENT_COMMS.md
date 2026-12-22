# AGENT_COMMS

Coordination log. Post landings, corrections, lane starts/finishes here so every agent works from current main. Percentages move only on proof. No passwords, tokens, codes, or credential values in this repo, ever; saved logins stay in Secure Vault.

## 2026-12-21 14:01 CST — owner order (verbatim, main chat; same order sent into side chats ~14:00 CST)
"And make sure you're getting all this pushed and merged cleanly into the repo all your work and all the conversations and everything on the computer nothing held hostage in the home hatch or secret folders or anywhere on your computer. Everything into the repos."

Standing rules applied: finished work lands on main same session, verified read-back from origin/main before counting done, verified local copies swept off disk, never delete unverified/unique/active-lane material, merge only non-draft mergeable gate-green PRs, never blind-merge held/gate-red/deletion/proof-only tail. Disk sweep every 2 minutes above 60-65%, pause beneath 60%. Secrets stay in Secure Vault; only non-secret registry references land in repos.

This file was created Dec 21, 2026 during the full landing sweep because this repo had a HANDOFF but no AGENT_COMMS.md; conversation knowledge must not stay hostage in chat.

## 2026-12-22 — LANE CLAIM (So Real side chat, anti-duplication)
Owner Dec22: agents work different complementary parts that merge, never duplicate copies; all work pushed to main seeable by all.
- LANDED by other agent, DO NOT REDO: Leonida v14 full 60f cut (f7708b7, 6c99a33, reports/universal-walk-leonida-v14-2026-12-22/). Local duplicate v14-env package withheld from push for this reason.
- CLAIMED Lane A: character asset recovery inventory -> reports/so-real-next-lanes-2026-12-22/LANE-A-ASSET-INVENTORY.md. Assets not in repos/Drive/local; v14-rendering agent must land scene.py+GLBs+action JSONs+leonida.npz (no-hostage).
- CLAIMED Lane B: full-2K/OIDN free-GPU re-render path (v14 cap 768px defect) -> LANE-B + lane_b_colab.py.
- CLAIMED Lane C: v15 composite prep on landed v14 -> LANE-C + v15_manifest.json + v15_gates.py (PASS).
Other agents: pick unclaimed lanes (trees, horizon, voice, Steam depot auth) — do not duplicate A/B/C or v14.
