# So Real v64 — spacewalk/ISS + connected GTA US + new angles — Muse Fringe
Date 2026-12-30. Owner 15:29 CST: keep upgrading, pull GTA6 spacewalk + GTA5/6/FiveM/SixM mod community, full GTA United States from all games, progress not same angle/picture.

## Spacewalk (Zenith) exact state
Zenith by felipe (@elfu__), GTA6 unofficial PC port: runway -> orbit -> ISS-like station pads 01/02 -> zero-G EVA -> reentry. WIP, NO public download, NO GitHub (underported.com/stories/gta-6-spaceship-mod-zenith/, gtavi-mods.net/guides/gta-6-zenith-spaceship-orbit-mod/). Nothing fake pulled under its name. Built flow parity real instead:
- NASA ISS public domain glTF pulled verified: 44,495,916 B, SHA256 26dba905..., 247,547 tris, real scale 111.99x58.84x69.04m, named module/airlock/panel nodes. space/ISS_stationary.glb (not in repo, 44MB; manifest hash in SPACE_REPORT.md)
- EVA physics real orbital mechanics: Clohessy-Wiltshire LVLH RK4, 408km/92.58min/7668.1m/s, tether spring-damper, SAFER thrust, PD docking capture 170.6s overshoot 0, station-keeping dv 0.779m/s/orbit. 10/10 gates PASS (space/eva_sim.py, eva_results.json, eva_wiring.json state machine).
- Render still-v64-iss-earth.png 1280x720 Cycles16 OIDN, NASA ISS + NASA Blue Marble Earth, eye-checked. Backdrop limits named in SPACE_REPORT.md (no clouds/stars faked).

## Connected GTA United States
us/gta_us_registry.json validated: 37 cities (24 canon III/VC/SA/LCS/VCS/IV/EFLC/V/Online/VI Leonida, 4 Rockstar-universe Carcer/Bullworth/Cottonmouth/Anywhere, 9 Project Eagle originals labelled concept-only, no Eagle assets downloaded - stolen-work controversy noted), real lat/lon anchors, 1:225 playable coords, 512m streaming cells, extent 19.85x10.04km, 11 routes haversine: I-10 Los Santos-Vice 2432.6mi/17.40 playable km, I-95 1542.4mi, I-80 San Fierro-Liberty 2718.0mi, I-5/I-15/I-75/I-90/I-35/US-101/A1A/SA loop. LS-Vice direct 2335.6mi matches v39.
Mod pulls verified HEADs: Awesome-Craft-GTA6 4a0422e9 (43-tool index), Nick-Anim-Editor-Fivem 7314e7ef (.ycd keyframe editor mp rigs RSC7 export). DurtyFree/gta-v-data-dumps HEAD b65684e0 verified NOT cloned - execution-risk halt, owner go-ahead needed. SixM no product/files. Readable GTA files held 0, Xbox encrypted, nothing pirated/leaked.

## New angles (not same picture)
scene_v64.py CAMMODE aerial/reverse/side/rooftop on v63 exact district, 1280x720 SAMPLES12 (side rerun SAMPLES8/TEXCAP2048 after OOM kill 137, stale copy caught by hash and deleted) ATHR0.08 BOUNCES6 OIDN QUALITYGATE pass, exact self-collision Kiriko +4.0 Megami -3.8 contact Adri +19.1, sole-lock +4.0.
Eye-checked: aerial district/cars/trio; reverse trio backs wet road reflections skyline; rooftop trio sidewalk/hydrant/props; side profile stride.
Defects plain exposed by new angles: v63 facade spans float as panels from aerial/reverse (no backing building), background footprint buildings slab/window-grid, horizon flat tan wall in reverse, lane strips raised, sidewalk slab grid readable, Megami face shadowed distance, SAMPLES12 not 32, stills not full60, Dani/Lilith missing, temporary CC0 never claimed GTA, no voice, ascent/reentry + EMU suit not built, US registry geometry not built yet (LS/Vice I-10 cells first).

Ranked next: 1) facade spans backed by real building volumes + footprint buildings facade-kit (aerial-proof); 2) NASA EMU suit + suited EVA in scene; 3) build I-10 corridor cells LS<->Vice; 4) DurtyFree go-ahead pull; 5) full60 Kaggle SAMPLES32.
— Muse Fringe
