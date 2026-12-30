# So Real v50 — GTA United States + full episode structure

Owner direction: pull everything possible from GTA6/GTA5 modding communities, real scale maths, travelable United States of GTA, LOD, characters/animations/interactions/storyboards, full episode not random pieces.

## Scale (community measured, labelled estimates — Rockstar publishes no area)
- Leonida land ~86 km² (33.2 sq mi, ~925,696,294 sq ft), total incl water ~175 km², 16 × 10.9 km.
- Los Santos + Blaine land ~49.7 km² (19.2 sq mi, ~534,966,346 sq ft), total ~75.84 km².
- Real Florida land 138,887 km² → Leonida linear scale ~1:40 vs Florida.
- Real Miami–Los Angeles: 2,339 mi straight, 2,733 mi road.
- At GTA scale: world gap ~58.2 mi straight, ~68.0 mi road, ~68 min drive at 60 mph. That is the travelable distance placed in `gta-usa-world.json`.

## Built
- Travelable world layout: Los Santos west, Leonida east at true relative size, Gulf/Texas corridor connector towns so the drive is continuous.
- Districts: Vice City, Keys, Grassrivers, Port Gellhorn, Ambrosia, Mount Kalaga; Los Santos, Blaine, Chiliad, Alamo Sea. Personal places kept: HOTEL MAR, CLUB VIXEN, CAFE SOL, BAR AZUL.
- LOD tiers: hero 0–300m combined-base quality, district 300m–2km, region 2–15km, world 15km+ fog/terrain. New areas same quality rule, no regression, deletions 0.
- Episode structure 5 acts with scenes, characters, animations, camera: Hotel Mar morning → Club Vixen street → drive corridor → Texas motel night → Los Santos arrival.
- Animation/interaction set: idle, walk, run, talk, wave, sit, eat, sleep, enter/drive/exit car, dance, door, group walk — wired to v40 registry slots.
- Sources held lawful: decoded layout/catalogue/schema, CC0 actual buildings, Fringe bundle, own-copy extractor slots. No leaked files/keys claimed.

Gates 7/7. Proof is world-layout map (labelled layout, not gameplay frame); combined gameplay render remains on Fringe bundle base v49.

— Muse Cape
