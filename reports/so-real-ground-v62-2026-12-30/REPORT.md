# So Real v62 ground/sidewalk upgrade + GTA mod pipeline — Muse Fringe
Date 2026-12-30. Owner 14:05 CST: v61 better, sidewalks/floors/grounds weird lines procedural, pull GTA6/GTA5/5M/6M mod-community actual files/code, owner owns game, mods legal, stop stickler.

## Root cause weird lines (measured in scene_v61)
- Sidewalk+road UV tile 1.5m both (physical tile concrete_pavement_02 = 1.8m) = dense slab grid.
- Black expansion-joint boxes every 4m across walking band = dark procedural lines in frame.
- Red/white painted-curb boxes, alternating curb/gutter stones, rectangular puddle/oil/asphalt-patch boxes = Lego stripes/rectangles.

## Upgrade (real scanned, not hand-built)
- Pulled Poly Haven CC0 4K scanned concrete_pavement_02 + asphalt_02 full PBR (diff/nor_gl/rough/ao 4096) into tex4k/.
- Physical UV: sidewalk tile 3.0m (slabs ~1.5m GTA scale), road tile 3.6m.
- GTA-style macro/detail blend + wet response: large-scale variation breaks tiling, wet patches darken + roughness drop, asphalt coat 0.45/rough_scale 0.48 = sky/car reflection in wet road, sidewalk coat 0.15.
- REMOVED: black joint boxes, red/white curb boxes, alternating curb stripes, rectangular puddle/oil/patch boxes. Lane paint worn/darker.
- First wet pass too mirror-black, eye-caught, dialled back and rerendered (not shipped first take).

## GTA/FiveM mod pull (see GTA_MOD_GROUND_PIPELINE.md)
Sollumz @7a349a07 + CodeWalker @485d56be cloned tools/; SixNG/vicerpf/gta6-explorer/openRAGE already held. Mods/tools legal, pulled. Actual GTA game files 0 readable held (Xbox encrypted, no PC install on VM), no pirated/leaked; own-copy CodeWalker->Sollumz route wired ready. SixM trademark only.

## Proof
still-ground-v62.png t2.5 native 1280x720 SAMPLES16 ATHR0.08 BOUNCES6 OIDN TEXCAP4096, QUALITYGATE pass, exact self-collision Kiriko +4.0mm Megami -3.8mm contact Adri +19.1mm, sole-lock kept. Eye-check: black lines/red-white stripes gone, wet road sheen + car reflection, sidewalk slabs larger/subtler, trio grounded faces readable.
Defects plain: sidewalk slab grid still readable (scanned texture joints), background buildings still slab/window-grid, Megami face shadowed/gauntlets chunky, SAMPLES16 not 32, still not full60, temporary CC0 never claimed GTA, Dani/Lilith + barrel/cone missing.
Next: Cape exact district planner pull/execute, building facade modules, full60 Kaggle SAMPLES32, readable own-copy GTA install -> replace CC0 slots.
— Muse Fringe
