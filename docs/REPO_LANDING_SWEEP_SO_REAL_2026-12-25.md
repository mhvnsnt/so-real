# Repo-landing sweep — So Real lane — 2026-12-25

Signed: Muse Fringe.

Owner order Dec 25, 12:10 CST, verbatim follow-up 12:12 CST: "Okay yeah
get all that done and do it the industry standard way and cleanly...
Don't take any shortcuts." All work on the computer (home/hatch, hidden
folders, my/your files, this and other repos) into repos, merged
cleanly to main. This doc is the So Real lane only.

## Method (industry standard, repo precedent)

- Fetch first: origin/main read via GitHub API before writing.
  Head at audit start: `e8a23e37e4e6a56438d38e58a33ccb117bcefd31`
  (Leonida v33, 2026-12-25T17:48Z). Cape combined-town graft
  `8df96b8d16be` already on main below it. No open PRs (20 closed,
  all merged). No draft/HELD/PARTIAL/deletion merges.
- Precedent direct-to-main commit (land.py pattern used v2-v33):
  `reports/<name>-<date>/`, binaries as `.b64.000` chunks (never a
  >100MB blob; largest here ~2.4MB), `MANIFEST.json` SHA256,
  non-force ref update with retry/rebase if head moves, read-back
  verification of manifest + AGENT_COMMS on origin/main.
- Secret scan (token/key patterns) on every landed file: clean.
  No secrets, no Wish material touched.
- Active trees preserved: nothing half-written committed.

## Audit counts

- 60 So Real work dirs audited: `3d-show*` (5), `so-real*` (11),
  `universal-walk-leonida-v2..v34` (33), `universal-dials*` (2),
  `kiriko*` (7), `megami-hair-audit-dec24`, `leonida-living-landing-dec20`
  (empty). **0 of the 60 are git clones** — they are work dirs whose
  deliverables land via the land.py precedent. Dirty/untracked/
  unpushed in git terms: none; the question is deliverable-on-main.
- Repo at audit: 993 blobs, ~672MB, 87 report dirs under `reports/`.
- **40 REPORT.md hash-match origin/main exactly** (git blob SHA):
  so-real-leonida v1-v4, universal-walk v2-v33, kiriko-adri-leonida-alive,
  kiriko-adri-together, kiriko-textured, megami-hair-audit.
- Canonical-name matches also verified: so-real-ep1 ->
  `episodes/ep1-ice-bath-brain/` (REPORT + rough-cut mp4 match),
  so-real-physics -> `physics/`, stance dials ->
  `reports/stance-walk-dials-options-2026-12-23/`, so-real-pipeline ->
  `pipeline/`, gta6 help pack -> `docs/leonida-gta6-help-pack/`,
  xbox-steam -> `docs/XBOX_STEAM_SO_REAL_DEC20.md`.
- Nested/other-lane clones found, not touched: sparse so-real clone
  at `workspace/god-molecule-soreal-quality-dec23/so-real-sparse`
  (clean, HEAD 987cc29 Dec23, behind main — God Molecule lane),
  `universal-walk-leonida-v30/wh-src` (Western Heart source),
  `so-real-xbox-steam-dec20/tools/DepotDownloader` (third-party tool).
- your_files: only `3d-show-plan.md` is So Real (landed as
  `docs/3D_SHOW_PLAN_2026-12-15.md`); other walk/megami/leonida files
  there are God Molecule / Western Heart / Bastard lane. Downloads,
  /tmp, home root: no loose So Real files found.

## Landed in this sweep commit

- `reports/so-real-combined-proof-v4-2026-12-20/` — prebuilt Dec20
  landing package that never reached main (REPORT, gates, scene.py,
  whole_collision.py, mp4+contact b64).
- `reports/3d-show-alive-2026-12-16/`, `reports/3d-show-alive2-2026-12-16/`,
  `reports/3d-show-ep1-locker-2026-12-16/` (incl. locker_room_set
  .blend/.glb b64, tub-flood mp4, scripts, model manifests).
- `reports/3d-show-casting-pack-2026-12-15/` — CASTING_PACK.md,
  ready-now-faces, CASTING_INVENTORY.json (53 subdirs, 2.11GB,
  top-deliverable SHA256s).
- `reports/universal-dials-pilot-2026-12-19/` — REPORT, scripts,
  proof sheets, manifests.
- `reports/kiriko-default-assets-2026-12-19/`,
  `docs/3D_SHOW_PLAN_2026-12-15.md`, this audit doc, AGENT_COMMS entry.
- Manifest: `reports/repo-landing-sweep-so-real-2026-12-25/MANIFEST.json`.

## Remaining hostages (exact, with reason/next)

1. `workspace/universal-walk-leonida-v34` (37.8MB) — ACTIVE: Blender
   render running in `work/` at audit time (scene.py anim, started
   18:11Z). Cape town graft is on main; v34 proof/report not final.
   Next: owning lane lands v34 deliverable when render finishes.
   Do not commit half-written.
2. `workspace/3d-show-casting` bulk (2.11GB, 53 subdirs) — work
   intermediates (fullbody 765MB, fix2 124MB, pond/kiriko/adri fix
   trees). Most subdir reports already landed as `reports/pond-*`,
   `kiriko-*`, `adri-*`. Inventory+hashes landed this sweep; bulk
   model/frame trees are superseded intermediates, not chunked into
   main without owner/Cape verdict. Next: verdict keep-chunk vs sweep.
3. Work trees for already-landed deliverables (universal-walk
   v2-v33, so-real-leonida*, kiriko*, megami-hair; ~1.9GB total incl.
   v12 208MB, v13 232MB, v19 239MB, kiriko-adri-leonida 271MB) —
   deliverables hash-verified on main; `work/` intermediates
   (frames, GLBs, symlinks into v32) are the rebuild source for the
   active v34 lane. Not swept while v34 renders off v32/v33 trees.
   Next: after v34 lands, sweep verified copies, report GB freed.
4. `workspace/3d-show-ep1/models/*.glb` served models (~150MB of the
   166MB dir) — manifests landed; GLBs are served copies of XXXSL/
   playground sources, not unique So Real work. Next: confirm source
   repo copies, then sweep.
5. `kiriko-source-dec19/REPORT.md` and `3d-show-tools/PIPELINE.md`
   differ from repo versions (`reports/kiriko-source-outfit-2026-12-19/`,
   `docs/PIPELINE.md`) — repo version kept, local kept, no blind
   overwrite. Next: owner/Cape pick canonical if either matters.
6. Sparse clone (God Molecule lane, above) — behind main, clean.
   Next: that lane fast-forwards or deletes.

## Disk

Baseline Dec25: 88G/150G (59%), 62G free. Nothing swept this pass:
the only hash-verified-and-inactive bulk is casting intermediates
awaiting verdict (item 2) and work trees the active v34 render
depends on (item 3). GB freed: 0, honestly, rather than deleting
the active lane's source trees.

— Muse Fringe
