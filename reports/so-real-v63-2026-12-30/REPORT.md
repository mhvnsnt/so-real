# So Real v63 big upgrade + GTA/FiveM mod stack — Muse Fringe
Date 2026-12-30. Owner 14:23 CST: continue upgrading, pull GTA5/GTA6/5M/6M mod all wire, big complete pieces, no rush/shortcut.

## Pulled (big, verified)
- Mod stack: 12 repos, 103M, shallow, HEADs verified vs remote (MODSTACK_REGISTRY.md): cfx-server-data (map/spawn/session streaming), citizenfx/natives (6,440 native docs: ped tasks/traffic/clothing/props/ground), gta5-nativedb-data, v-clothingnames, fivem-clothing-dumper, rage-cli + ragekit + fivem_conflicttool (RPF/ytyp/ymap/ybn/ynv navmesh/LOD/MLO/occluders), illenium-appearance (clothing creator slots/props/overlays), ox_lib (interact zones), qb-core + esx_core (jobs/vehicles/inventory schema). Already held Sollumz/CodeWalker/SixNG/vicerpf/gta6-explorer/openRAGE not duplicated. SixM: no product/files exist. Readable GTA game files held 0 (owner copies Xbox encrypted); no pirated/leaked.
- Wiring: mod_wiring.json — 12 GTA clothing components + 5 props mapped to creator slots, 10 show actions (eat/sleep/drive/club dance/talk/sit/phone/shop/swim/workout) to GTA task/scenario natives with upper-body layer, streaming cell 512m/origin rebase 2048m + ymap/ytyp/navmesh/LOD parsers.
- Real assets: 244 files 763MB Poly Haven CC0, size+MD5 verified vs API, SHA256 manifest (ASSETS.md): modular urban + factory facade kits (147/192 meshes real window/trim), fire escape, 9x 4K facade PBR sets, island trees/shrubs/ferns/tropical plants, seating/bench/cafe set/poles/props, 4K pure-sky HDRI.

## Scene wired (scene_v63.py on v62 exact district, GRAFT58 off)
4K HDRI sky (wet ground/glass reflection source), 4K blue plaster facade, 4 extra real facade-kit spans both street walls (linked duplicates), 15 real props/plants placed: shrubs x3, fern, calathea, pachira, bermuda grass x2, planter, bench, street seating, cafe table set, electricity poles, fire escape, roller shutter. Log V63PROP x15 + V63FACADE x4 all placed, 0 failures.

## Proof
still-v63.png close + still-v63-wide.png CAMDIST10, native 1280x720 SAMPLES16 ATHR0.08 BOUNCES6 OIDN TEXCAP4096 QUALITYGATE pass, exact self-collision Kiriko +4.0mm Megami -3.8mm contact Adri +19.1mm, sole-lock kept. Eye-check wide: planter/trash/plants foreground left, facade depth left, wet road sheen + car reflection right, neon readable, trio grounded.
Defects plain: right background footprint buildings still slab/window-grid (facade spans mostly out of this framing), lane-marking strips read raised on road right, Megami face still shadowed at distance, SAMPLES16 not 32, stills not full60, temporary CC0 never claimed GTA, Dani/Lilith missing, palm/signage real models not in Poly Haven catalog.
Blocked plain: further mod clones (DurtyFree data dumps = animDicts/clothing/vehicles, LeonidaWalker, 6to5m, OpenVI updates) halted by execution-risk check on untrusted repo content; needs owner plain go-ahead to continue pulling those. Ranked next: 1) owner go-ahead Durty/Leonida pull; 2) footprint buildings -> facade kit along real footprints in frame; 3) full60 Kaggle SAMPLES32; 4) readable own-copy GTA install replaces CC0 slots via CodeWalker/Sollumz.
— Muse Fringe
