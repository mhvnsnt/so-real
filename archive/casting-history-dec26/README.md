# Casting work-history / methods archive — Dec 26, 2026 — Muse Fringe

Complete `3d-show-casting` tree (1,650 files / 2,113,038,557B + 1 symlink) archived
as 6 tar packs in release `casting-history-2026-12-26`, labels/history intact.
Owner decision Dec 26 07:59 CST verbatim in REGISTRY.json and AGENT_COMMS.md:
this is the logged/labeled history of the work and methods, kept so any method
can be revisited. Archiving is not approval of any candidate inside; per-folder
REPORT/labels inside the packs carry their own APPROVED/NOT status.

- `MANIFEST.json` — every file path/bytes/SHA256, secret-scan result (held 0,
  1 false positive allowlisted exact), release part digests.
- `REGISTRY.json` — subdir index (files/bytes per casting folder), restore route.
- `gate.py` — exact-count gate; `gate.py --online` also verifies release digests.

Restore: `gh release download casting-history-2026-12-26 --repo mhvnsnt/so-real`,
untar parts 1-6 in order, verify per-file SHA256 against MANIFEST.json.
