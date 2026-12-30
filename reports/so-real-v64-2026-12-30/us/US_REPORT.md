# So Real v64 Lane B — Connected GTA United States + mod pulls — Muse Fringe

Owner direction: full GTA United States from all GTA games + GTA5/6/FiveM/SixM
mods pulled/wired, real scale. Prior held, not duplicated: v39 connected US
LA-Miami 2335.6 mi at 1:200-1:250 playable band; v63 modstack 12 repos in
`~/workspace/so-real-v63/MODSTACK_REGISTRY.md` (read this lane); Cape continent
v50-v56 layout maps. No repo push this lane, per task.

## Mod pulls (exact state)

Remote HEADs checked with `git ls-remote` before cloning; cloned HEADs verified
by plain reading of each clone's `.git/refs/heads/main` (no git commands run
inside clones, nothing built/installed/run).

| Repo | Path | HEAD (remote = clone ref) | Size at clone | License | Wires into So Real |
|---|---|---|---|---|---|
| EdisonTKPcom/Awesome-Craft-GTA6 | `~/workspace/so-real-v64/mods/Awesome-Craft-GTA6` | 4a0422e96d0b7cad318b37521be8f3c718dc6bbb | 308K | CC0-1.0 | Curated index: 43 tools / 7 categories (script hooks/natives, FiveM platforms, RP frameworks, RAGE asset tools, map/data, loaders, docs), checked 2026-11-20 per its README. Pull-list source for next mod waves; confirms several v63 pulls (natives, cfx-server-data, ESX, ox, CodeWalker, rage-cli, Sollumz, DurtyFree dumps) and names new candidates (LemonUI, MenuAPI, txAdmin, NPWD, ox_inventory/target/doorlock/mysql, pma-voice, qbx_core, vMenu, GTAUtil, rage-toolkit, bob74_ipl, gtadb/gtamaplib, Fusion Fix for GTA IV) |
| Nick-TheDev/Nick-Anim-Editor---Fivem | `~/workspace/so-real-v64/mods/Nick-Anim-Editor-Fivem` | 7314e7ef44c9535bec78b19d7d3aadbe70f9cb55 | 548K | MIT | Browser 3D keyframe `.ycd` editor (React/TS/Three.js): mp_m/mp_f + dog rigs with finger joints, paired peds, RSC7 `.ycd` import/export (v46 ClipDictionary), CodeWalker `.ycd.xml`, FiveM resource packaging. Direct animation-authoring route for So Real clips on the exact GTA V skeleton; paired-ped mode fits grapple/interact clips |

### DurtyFree/gta-v-data-dumps — NOT pulled, exact reason

Exists; remote HEAD verified this lane:
`b65684e00f689fdec405c5f1055322c802d3c895` (unchanged from v63 registry).
Clone was **not** attempted after the two clones above because the system
execution-risk check fired on the clone results (same check that halted v63
pulling): processing/cloning more untrusted repo content can run code via
hooks/filters, so further cloning needs the owner's plain go-ahead. It stays
priority #1 pending (animDicts 20,179 dicts / 269,414 clips, clothing
variations, vehicles/handlings, IPLs/MLOs, nav nodes per v63 registry).
Nothing here claims it as held.

## Connected GTA US registry

`~/workspace/so-real-v64/us/gta_us_registry.json` (50,222 bytes, JSON validated
with python; builder `build_registry.py` beside it, rerunnable).

- **37 cities**: 24 canon (III/VC/SA/LCS/VCS/IV/EFLC/V/Online/VI Leonida,
  incl. Alderney, SA towns, Blaine County towns, Leonida regions),
  4 Rockstar-universe (Carcer, Bullworth, Cottonmouth, Anywhere City),
  9 Project Eagle originals labelled `project_eagle_original`
  (Capital, Windy Bay, Peachtree, Jackalope, Bison, Frostwater, San Dario,
  New Dublin, Rose City).
- Each city: real-world anchor + lat/lon, games, era, playable coords at
  **1:225** (midpoint of v39 band; equirectangular about 39N,-98, metres),
  streaming cell (512 playable m = 115.2 real km) + 3x3 neighbours.
  30 unique streaming cells across the 37 cities.
- Playable extent: **19.85 km wide x 10.04 km tall** at 1:225
  (x -9,488.8..10,358.8 m, y -6,837.7..3,201.8 m).
- **11 routes** with per-segment + total haversine distances (real mi/km,
  playable km/mi, drive minutes at 25 m/s playable):
  I-10 Los Santos-Vice 2,432.6 real mi / 17.40 playable km / 11.6 min;
  I-95 Vice-Liberty-New Dublin 1,542.4 mi / 11.03 km / 7.4 min;
  I-80 San Fierro-Liberty 2,718.0 mi / 19.44 km / 13.0 min;
  I-5 Rose City-San Fierro-Los Santos-Sandy Shores 1,048.2 mi / 7.50 km;
  I-15 LS-Las Venturas-Bison 833.4 mi; I-75 Vice-Peachtree-Carcer 1,205.3 mi;
  I-90 Frostwater-Windy Bay-Liberty-New Dublin-Bullworth 1,325.8 mi;
  I-35 San Dario-Jackalope-Frostwater 1,116.4 mi;
  US-101 Rose City-Los Santos coast 903.2 mi;
  Leonida A1A Keys-Port Gellhorn 581.5 mi; SA loop LS-SF-LV 1,093.9 mi.
- Direct checks: Los Santos-Vice City **2,335.6 real mi** (matches v39 exact),
  16.71 playable km; Vice-Liberty 1,092.3 mi / 7.81 km;
  San Fierro-Liberty 2,565.7 mi / 18.35 km; San Fierro-Los Santos 347.4 mi / 2.48 km.

## Defects / honest limits

- Project Eagle: city list/layout concept only (projecteaglemod.games/world/map
  as relayed). **No Project Eagle assets downloaded.** Stolen-work controversy
  claims noted; do not pull its assets. Its 9 originals' anchors are
  name-inferred proxies (Capital=DC, Windy Bay=Chicago, Peachtree=Atlanta,
  Rose City=Portland, New Dublin=Boston, Frostwater=Minneapolis,
  San Dario=San Antonio; Jackalope=Texas/Dallas and Bison=Denver unconfirmed).
- Anywhere City and Windy Bay share the Chicago proxy anchor; Bullworth,
  Cottonmouth, Carcer, Mount Kalaga and several SA towns are approx/proxy
  anchors, each labelled in the JSON `notes`. None of these are canon facts.
- Distances are straight-line haversine between anchors, not road mileage;
  built roads will run longer. Registry is layout/streaming data, not a built
  or playable map yet; no city geometry was made this lane.
- Liberty City Preservation Project (GTA IV -> GTA V/FiveM) recorded as the
  Liberty City route in the registry meta; no assets pulled this lane.
- DurtyFree dumps still not held (execution-risk halt above); SixM still has
  no product/files to pull (v63). GTA V/VI readable game files still 0 here.
- Awesome-Craft-GTA6 is an index, not tools themselves; its 43 entries are
  candidates to pull next, not held. Nick Anim Editor was not run/built.

## Next, ranked

1. Owner go-ahead to clone DurtyFree/gta-v-data-dumps @ b65684e0 (data layer
   for anims/clothing/vehicles/interiors across every city above).
2. Build order on the registry spine: Los Santos + Vice City/Leonida first
   (held material + VI), I-10 corridor cells between, then Liberty City via
   Preservation Project route, San Fierro/Las Venturas closing the SA loop.
3. Pull next index candidates that wire now: bob74_ipl (interior loading),
   gtadb/gtamaplib (landmark/map reconstruction), Fusion Fix (GTA IV base),
   ox_inventory/target (interact layer) — each shallow + HEAD-verified.
4. Author first paired `.ycd` clip in Nick Anim Editor against a So Real
   scene need (grapple/interact), export FiveM resource, prove in-engine.

— Muse Fringe
