# Universal Walk Leonida v37 — Kaggle GPU pack + neon/lash/tiger/gauntlet/face FULL60
Signed: Muse Fringe. Date: 2026-12-26.
Owner Dec26: next So Real Kaggle GPU full60, neon, lash, tiger,
gauntlet, face. Land signed Muse Fringe.

## Deliverable
- universal-walk-leonida-v37-kaggle-neon-lash-tiger-gauntlet-face-full60.mp4
  60f 5.0s native 1280x720 12fps CRF16, 5,953,988 bytes,
  sha256 7266335f8485e7745dfdf35230331550ea8d5a46ca7893ceb635f2261c5f6262.
  Above v20 floor SAMPLES2 ATHR0.08 BOUNCES6 OIDN tex512/girl768
  QUALITYGATE pass, no grain eye-checked f1/11/21/31/41/51/60.
  Megami centre Flora + A2 locked, trio walks/templates unchanged.
- contact-sheet.jpg + megami-face-closeup.jpg (f31 crop).

## Kaggle GPU (exact state)
- Root cause v36 script could never GPU: scene.py hardcoded
  cy.device='CPU'. Fixed env CYCLES_DEVICE (GPU on Kaggle).
- Scene made self-contained pack-relative (pack/models, pack/parts,
  pack/leonida): Adri hair1/top-pants restored from casting-history
  release part1, SHA256 verified vs MANIFEST (cc4b3563 / 56bc2568).
  Textures downscaled to 768 cap in dataset copy only (scene caps
  512/768 at render, quality floor unchanged).
- Private dataset marsfmmg/so-real-v37-scene-pack uploaded
  (work.zip 197MB, upload successful). Kernel
  marsfmmg/so-real-v37-kaggle-gpu-full60 pushed, GPU T4x2,
  status QUEUED at land time (not run yet, not claimed).
  Kernel embeds post-upload scene fixes (gauntlet/neon) as patches.
- This full60 rendered local CPU same scene/quality as proof while
  Kaggle queued; GPU frames replace when kernel completes.

## Fixes
- Neon visible: was across-street perp-10.9 z4.6, 70deg off camera
  axis + edge-on/mirrored. Now end-wall mount s-17.5 perp9.5/12.5/15.5,
  explicit basis X=-PERP/Y-up/Z=DIR, size0.42, emission3.5.
  CAFE SOL/HOTEL MAR/BAR AZUL readable in frame (tree partly covers
  HOTEL/BAR, named).
- Lash refit: glam_lashes unhidden, measured world-space refit to
  eye-bone line, delta [0,10.8,-1.1]mm, centre z1.529 vs eye z1.524,
  gate <18mm pass. Weights/hierarchy untouched.
- Tiger eyes: GNM flat irises dark brown -> amber (0.85,0.45,0.04)
  roughness0.25, pupils/sclera source untouched. Amber glint in
  closeup; small at trio distance, named.
- Gauntlet taper: conform max_disp 200mm was wing cause. Forearm-
  weighted verts (1768) pulled to Left/RightForeArm segment,
  radial max 114.1 -> 71.1mm. Hand/finger weights untouched.
  Still chunky armor read, wing reduced not erased, named.
- Face: fill 180 -> 460, closer/higher front (DIR*2.6, surf+2.1).
  Megami face readable f1/f20/f31, no longer black silhouette.

## Defects plain
- Dani/Lilith background peds MISSING this cut: swept local copies,
  symlinks broken; chunk parts in XXXSL-assets, clone content failed
  execution-risk check so not used. Ped guard skips named, RVO code
  kept. Restore owed (approval to use clone parts or other route).
- ground.bin.gz swept, scene road-surface fallback used; sole-lock
  gate still +4.0mm drawn surface.
- Kaggle kernel QUEUED, GPU proof owed; dataset size listed 0
  (processing) at land time.
- 12fps, temporary CC0 city never GTA/Steam, no voice.
- Lashes dark/small at trio distance; gauntlets still chunky;
  neon HOTEL/BAR partly tree-covered, CAFE at building/sky edge.

Next ranked: 1) Kaggle kernel complete -> GPU frames diff/swap;
2) Dani/Lilith restore + RVO proof; 3) owner verdict v37;
4) 24-30fps/1440p ladder; 5) Steam/GTA own-copy replacement.
— Muse Fringe
