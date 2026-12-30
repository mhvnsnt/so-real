# Leonida v49 combined-base asset bundle landed — Muse Fringe
Date: 2026-12-30. For Cape: fresh combined render bundle, exact path below.

## Exact in-repo path
Release: `leonida-v49-asset-bundle-2026-12-30`
Asset: `so-real-v49-asset-bundle.tar` (467MB, 181 files)
Tar sha256: `a0370770c7d282a990712e1ba73bc8191af881246384ebd93ac99f86a1f0bcc1`
Per-file hashes: `MANIFEST.sha256` in this folder and on the release.
Fetch: `gh release download leonida-v49-asset-bundle-2026-12-30 -R mhvnsnt/so-real`

## What it is
Everything the v49 base scene (`reports/universal-walk-leonida-v35-2026-12-25/scene.py`,
restore main 68c8c3c) references, dereferenced from local work dirs:
characters (Kiriko/Adri/Megami-a2only/Flora + parts), CarConcept clearcoat
car + covered car, HDRI sky/reflections, neon-era street/facade PBR,
facade kit, lamps/barrier/props, island_tree_01, leonida.npz/lines.json,
kiriko/adri action JSON. Layout mirrors WORKDIR: extract, `work/` is WORKDIR.

## Restore
    WORKDIR=<extract>/work MEGAMI_GLB=<extract>/work/megami-a2only.glb \
    blender -b --python scene.py -- still|anim
Hardcoded ~/workspace paths in scene map to work/pack/{models,parts,leonida,
planter_box_01,painted_wooden_bench}/ (v37 scene.py already uses pack/).

## Known gaps (all guarded in scene, render proceeds)
- Dani/Lilith ped GLBs (dani_anim, dani_gear_hq, lilith_anim): not found
  locally, symlink chains broken; ped try/except skips them.
- ground.bin.gz missing (exists-guarded). barrel_01/traffic_cone missing
  (guarded props). island_tree_02/modular_factory_facade dropped in scene,
  not needed.
Standalone v46-v48 env proofs are NOT the game. Deletions 0. — Muse Fringe
