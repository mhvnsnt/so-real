# So Real v68 — GTA VI decomp/community pull + enterable cafe + drive entry — Muse Fringe

Date: 2026-12-30/31 (America/Chicago). Base: v67 main `67e85eff`.

## Decomp pull (detail DECOMP_REPORT.md / registry.json / decomp_wiring.json)
31 NEW decomp/RE repos held shallow local `~/workspace/so-real-v68-decomp/repos/` (1,262.4 MB), nothing executed/built/run, own-python text/JSON parse only, validate 12/12 PASS.
- GTA6-Decompiled-Scripts: 18 PS5 scripts, 219,427 functions, prog5 shared lib 94,934, 5,678,918 lines, 2,765 named native calls, 530-opcode VM. Rockstar copyright/no licence: counts/names reference only, no decompiled code copied into So Real.
- Natives: Covllld 6,820; openRAGE-org 6,740 / 1,309,395 call sites; hash-database 6,831 rows / 4,722 named; SparkIV natives.json 4,721 / 61 namespaces (32 confirmed).
- Format/research: Puyodead1 RPF9/script/anim/bounds/navmesh/hair/shader docs + zscript disassembler; StringsDatabase 1,176,062 lines; namehash 7,823 confirmed; PercyStar/Percy6Stars, rpf9-explorer, Two-Play/openRAGE, ragetools/openrage, OpenSix x2, forge9 shader disassembler, chomp, ViceViewerVI, 6stars x2, rage9-re, nativ64, 6to5m and more (full table DECOMP_REPORT.md).
- Wired decomp_wiring.json: ped-task/vehicle/clothing/interior/weather/ground-probe/anim/camera native names mapped to So Real actions (ground probe GET_GROUND_Z_AND_NORMAL_FOR_3D_COORD etc.), format-spec lists script/anim/navmesh/collision/cloth-hair/shader/map. Names/counts only.
- Excluded plain: q8j-dev matching decomp catalogued (441,667/441,667 functions, 168,684 exact, 75.08% avg) then removed >300MB rule; leonida-forge 952.7MB removed same rule, research repo held; OnlyMoisties native-db removed per its no-AI-agent notice, data unused. No 404/DMCA. Readable GTA install 0 held (Xbox encrypted), nothing pirated/leaked claimed.

## Scene upgrade (detail SCENE_REPORT.md)
- Enterable CAFE SOL interior anchored to building mass: thick brick facade real window openings/glass, recessed glass door flush threshold, room depth/side/back walls/ceiling+beams/roof, counter/back-bar/menu/pendants warm light, real CC0 table/chair/bench/planter. No floating panels. Trio path passes entrance.
- Drive: real car interior kept, driver door open on hinge (15 parts), Adri seated in opening reaching wheel, authored pose labelled, no GTA clip claimed. Full seated cabin tried, did not read (low cabin), fallback used plain. Hand residual L154/R266mm, pedals/both-hands NOT proven.
- Gates: trio walks unchanged, Megami Flora+A2, Dani/Lilith background, self-collision Kiriko +4.0 / Megami -3.8 contact / Adri +19.1mm, sole-lock 4.0mm, PEDAVOID 120.9mm, QUALITYGATE pass, 3 stills 1280x720 SAMPLES4 OIDN eye-checked no grain. TEXCAP1024 after OOM, full60 NOT rendered (RAM/OOM), owed.

## Defects plain
Slab background buildings remain; SAMPLES4 stills not 32, no full60 v68; drive pose authored/residuals named; decomp data wired as names/counts/formats, no GTA code/clips/assets in scene; temporary CC0 city never claimed GTA; readable GTA install 0.

Ranked next: 1) full60 SAMPLES2 cafe+drive, taller-cabin seated steer; 2) native-name action wiring into eat/sleep/dance/drive graphs; 3) wardrobe 43-slot; 4) club interior + interior camera; 5) Kaggle SAMPLES32.

— Muse Fringe
