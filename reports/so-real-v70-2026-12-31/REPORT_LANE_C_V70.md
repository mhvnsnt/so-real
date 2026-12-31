# So Real v70 Lane C — source + taller car + GTA6 pull/wiring — Muse Fringe
Date 2026-12-31 America/Chicago. No scene edit, no render, no repo land (parent lands).
Cloned code never executed/built/run; names/counts/anchors/params only; no pirated/leaked;
readable GTA install held = 0. Disk 67% before and after (50G free); new material 170MB total.

## Held inventory, exact dedup
- v65: registry 13 + mods 5, overlap VISE/vicehook = 16 unique held (not 18; 18 was
  13+5 double-counting the 2 overlaps — corrected here).
- v66: 38 held, 0 overlap with v65. v68 decomp: 31 cloned held (+3 catalogued/removed:
  q8j gta-6-decompile >300MB removed, leonida-forge 952MB removed, OnlyMoisties native-db
  excluded by repo notice), 0 overlap prior.
- v63 modstack pulled: 12 (FiveM/GTA5 tools). v69 new: DurtyFree/gta-v-data-dumps 1.
- UNION held cloned dedup before v70: 98 repos.
- New v70 pull: 28 repos, all cloned shallow depth1 blob-filtered, 110.1MB excl .git,
  HEAD/license/size/files in new_gta6_repos.json. UNION after v70: 126 repos.

## Newly pulled 28 (HEAD short / licence API / MB excl .git)
Traffic: KevinMilesCode/GTA6-NPC-Traffic-Reactions bef7ee48 NOASSERTION 0.02;
banane-dev/GTA6-MakeWay-Highway-Traffic cd804d7a none 1.32;
nocturnalworship5-glitch/gta6-autopilot-chauffeur 75f6ea2d MIT 0.86;
Viztay/Leonida-Police 640aed72 GPL-3.0 0.06.
Ped/hair/clothing: Buzzacar0/peds-novos-gta6 04e832bd MIT 0.15;
BenjaminEmag/gta6-extractor 7e7c4a34 GPL-3.0 8.7 (clothes/hair/tattoos own-copy GLB);
NatheJRosell/Hair-and-Skin-color-changer 4cbb2dba GPL-3.0 26.4;
shyncf-source/gta6-runtime-hashes (HEAD API empty, clone ok) none 21.78.
Vehicle: G0InTheS1/gta6-car-sleep 26ed8dbe MIT 0.02; genus-garland/gta6-vehicles
64346316 MIT 0.06; clientswebynite-blip/gta6-leonida-data (HEAD API empty) LICENSE file
present, API licence none 10.0; meta-hub/ugc-vehicles a413d2fa NOASSERTION 0.02;
Vonsek/gta5-to-gta6-asset-converter b4cd3f59 NOASSERTION 0.16.
Weather: K1tsune12/gta6-dynamic-weather-ps5 89240c4f GPL-3.0 0.10;
lowbit/ps5-gta6-weather 957ba11a GPL-3.0 0.12; gta6-snow/gta-6-snow-mod 2d59d624 MIT 1.13.
Interiors/map: Kash517/GTA6-Interior-Map 276d80bb none 2.23;
xuehongdaaaaa-a11y/gta6-hidden-map e7fa85a8 none 4.38.
Anim: CluckinDev/animations-gta6 cbce794e GPL-3.0 9.71; letilav0/VISE-Studio 23b3e8d0 MIT 7.93.
Format/decomp/natives: baragouinneur/ViceVI 0e0f07f0 MIT 5.96;
SentinelInteractive/0x52504639 bc63f132 MIT 1.04; appdoze/rpf9-rs 344c2bf1 MIT 0.14;
DSwave/Gta6-Shader-decompiler c72fdcf9 GPL-3.0 1.06; b1tninja/gta6 65783bbe none 0.24;
lhl1/gtb6-xbox-reverse-toolkit 42be0695 MIT 4.0; OnlyMoisties/gta6-native-invoker
38dcdea4 none 0.27; oakboat/gta6master c003f0b8 MIT 2.28.

## Search proof / gaps
GitHub API searches (in:name,description, sort updated, 30/page): gta6 traffic (130),
ped (1), hair (1), vehicle (61), collision (1), weather (10), interior (3), clothing (6),
animation (22), natives (36), rpf9 (51), gta6 decompile (2), leonida traffic (7),
gta vi mod (800), gta6 map (203), gta6 trainer (22). Deduped against 118 held URLs parsed
from registries. Relevant unheld pulled above; remainder was fan games/landing pages/
cheat menus/merch/clips or duplicates/forks. Named gaps still: no readable GTA install,
no .yft/.zft fragments (door hinge limits/seat bone transforms/composite children),
no stock vehiclelayouts.meta, no GTA6 clip durations/root motion, Zenith unreleased,
VODKA original DMCA-gone, ScriptHook VI repo not found, q8j/leonida-forge removed for size.
Web checked: docs.gtafactory vehicles guide (prior lane), 3DAssets/Innerscene/Mint/Grab3D/
Vinish car catalogs (this lane).

## Source data table (traffic/bounds/ped/hair/seat)
Full detail WIRING_SPEC_V70.md + v69 SOURCE_VEHICLE_ENTRY.md. Headlines:
- Ped capsule standard_female r0.25 segment z0.25..1.74, HeadHeight 0.74, ProbeRadius 0.1 (source).
- Bounds composite format + GTA6 type renumber (source); vehicle values GTA5 921 (source),
  GTA6 values not held; SUV COL_* OBBs measured.
- Traffic behaviour: Kronos yield/signal/personality/density, Nosee flash-to-pass,
  MakeWay horn-yield, NPC late-reaction/merge, autopilot collision avoidance (behaviour spec);
  gap/TTC/brake numbers authored in wiring spec, gated zero penetration.
- Seat/door indices, align->enter->in_seat taxonomy + counts, phase vocabulary (source);
  HairScale -0.275 registered NOT applied, hs=1.0 (owner reject fix).
- Weather 168 types/seasons/storm states, interiors 733, clothing 24k/27.8k counts (source catalog).

## Wired vs catalog-only
Wired via spec parameters for scene lane (patch-ready, not scene-edited here):
traffic OBB collision + car-ped yield + lane-change + personality/density;
ped capsule 0.25 + exact-mesh self/hair zero-penetration gates hs=1.0;
entry/seat/door anchors+phases on measured SUV; weather state machine parameters;
interior/clothing catalog targets on CAFE SOL + wardrobe systems.
Catalog-only honest: natives/format/decomp tools (own-copy route), anim dict names
(authoring targets, no clips), map POI counts, vehicle/weapon/pickup catalogs.

## Taller car verdict
USE Luxury Seven-Seat SUV, vinish.dev, CC BY 4.0, 10,526,816 bytes,
SHA-256 63835a530d919ccc93b93c9f32143fc2f25506186eb8026f4fdf4dfaae8b51b4,
luxury-seven-seat-suv-vinish.glb in this folder. Measured 2.354x1.848x5.165m,
door aperture top 1.719m, cushion ~0.80m, headliner 1.68-1.79m over driver,
separate Door_FL/FR/RL/RR hinge nodes 62deg, Steering_Wheel node, real interior
(seats/headliner/dash/pedals/belts), COL_* collision nodes, LOD0/1/2 (use LOD0).
Detail CAR_ASSET_V70.md. Credit line must ship.

## Files
REPORT_LANE_C_V70.md, WIRING_SPEC_V70.md, CAR_ASSET_V70.md, new_gta6_repos.json,
luxury-seven-seat-suv-vinish.glb, repos/ (28 shallow clones, local only, parent lands registry).
— Muse Fringe
