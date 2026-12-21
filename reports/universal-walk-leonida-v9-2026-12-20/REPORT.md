# Universal walk Leonida v9 — CC0 removed, GTA VI source route wired (2026-12-20)

Owner order Dec 20 19:31 CST: stop CC0 facade/car/textures on the Leonida
layout, use real GTA 6 material, research where animations/meshes/textures
come from online, pull legitimate, stop roadblocking.

## Research result (full: RESEARCH.md in this report folder)
- Legitimate tools pulled this lane: SixNG (holdmysocks/SixNG cee1b17),
  vicerpf (0x000NULL/vicerpf 8430ada), gta6-explorer (HolyRoses bbe8d5b),
  openRAGE (Two-Play e4515d1); OpenVI already held. Index:
  Ahmet-Dedeler/awesome-gta6-reverse-engineering.
- All export animations (61,500 clip dictionaries in anim.rpf), meshes
  (levels.rpf 523,532 entries; vehicles; packs.rpf clothing) and textures
  (texture dictionaries/.ttpf, BC1-BC7 + BCPack) to GLB/PNG/DDS, but only
  from your own readable GTA VI install (Xbox Series 1.0.2.1 folder with
  game_scarlett_master.exe + .rpf archives, ~224 GB). Every tool/mod site
  checked (gtavimods.org, VicePeds, VI Emotes, VIctory/VODKA/Mandy runners)
  ships no game files/keys/assets and requires that own copy.
- No legitimate download of extracted GTA VI meshes/textures/animations
  exists; sites offering the archives are pirated game copies (lookalike
  repos flagged malware by tool authors). Saves/Save Garage hold layout/
  catalogue/schema only, never meshes/textures/animations.
- Pipeline wired: export_gta6.sh in this folder runs SixNG index/export
  against an own-copy folder, exports local-only (never committed), GLBs
  wire into the scene environment slot left empty in v9.

## Scene change
- Removed: Poly Haven CC0 modular facade, covered cars, bench/planters,
  all CC0 PBR textures (facade/storefront/roof/asphalt/concrete/grass/curb).
- Environment now: real Leonida layout data only (building footprints/roof
  heights, road graph, sidewalks, ground grid from held Save Garage data)
  with data colours; exposure -1.05, sky/sun down, palette deepened,
  camera closer (3.9m). No authored cars/buildings, no CC0.
- Walks/idles unchanged from locked v6/v7 standard: shipped KirikoWalk/
  AdriWalk exact own-rig individual cadence, feminine idle -> walk -> idle,
  frame 1 already in idle stance (walk envelope 0 at t=0, blends 0.7-1.25s).
- Gates per frame: HAIRGATE 0.0mm, FLOORGATE sole +4.0mm drawn-surface
  clamp, SELFCOLL min clear positive, facing==velocity, camera front.

## Defects plain
- Environment reads flat/washed without GTA textures/meshes; that is the
  honest state until an own-copy export exists, not papered over.
- Grain remains (Cycles low samples on shared/throttled CPU, temporal
  denoise in encode), 10fps, no traffic/voice, background footprint
  buildings are data boxes awaiting real exported meshes at placements.
- XXXSL not landed (repo over quota).

Next ranked: 1) own-copy readable install on any machine -> export_gta6.sh
-> real cars/buildings/textures/female walk clips wired; 2) verify any
legitimate Xbox package-transfer method in community docs; 3) Pond/Megami/
Eirie on locked walk standard; 4) higher-sample render off-VM.
