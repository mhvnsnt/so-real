# So Real v63 Lane A — GTA5/GTA6/FiveM/SixM mod stack registry — Muse Fringe

Owner Dec 30 14:23 CST: continue upgrading, pull GTA5/GTA6/FiveM/SixM mod all wire,
big complete, no rush/shortcut. Lawful open-source mod-community tools/data only.
No pirated/leaked game files pulled. No cloned code was built, installed, or run;
plain text/license reading only.

## Status plain

12 repos pulled shallow (depth 1) into `repos/`, total 103M on disk, HEADs verified
from each clone's ref file and matching the remote HEAD checked before pulling.
Further pulling was halted by a system execution-risk check on the clone results:
processing/cloning more of this untrusted repo content can run code via hooks/filters,
so the rest of the stack (listed exact below) needs the owner's plain go-ahead
before cloning continues. Nothing below marked pending is claimed as held.

SixM: no product/files exist to pull (trademark only, per v62 pipeline doc).
Actual GTA V/VI game files: 0 readable meshes/textures/clips held here; owner
copies are Xbox. These tools wire in the moment a readable own-copy install exists,
and their data/systems wire into So Real now as reference schemas.

## Pulled and verified (12)

| Repo | Path | HEAD | Size | License (root file) | Wires into So Real |
|---|---|---|---|---|---|
| citizenfx/cfx-server-data | repos/cfx-server-data | bb4991a608977650e59c647961dcf39d7ea98599 | 1.1M, 88 files | none at root — reference only | FiveM core resources: mapmanager/spawnmanager/sessionmanager/chat etc. under resources/[managers],[system],[gameplay] — map-cell streaming, spawn points, session/player lifecycle model for So Real world cells |
| citizenfx/natives | repos/citizenfx-natives | 5a6e26227fc5e2f981e523605a51cdc44b73d326 | 28M, 6478 files | none at root — reference only | Full GTA V native API by namespace (45 top entries: PED/VEHICLE/ENTITY/GRAPHICS/INTERIOR/AUDIO/CUTSCENE…) — exact native names/signatures for ped tasks, traffic, clothing components, props, ground probes |
| alloc8or/gta5-nativedb-data | repos/gta5-nativedb-data | 424fb51b089049a9fbcebcc641500b1d44d255b4 | 6.0M, 33 files | none at root — reference only | natives.json + natives_gen9.json machine-readable native DB with hashes — codegen/lookup table for So Real systems naming |
| root-cause/v-clothingnames | repos/v-clothingnames | 84020cfa80b1a2fdc86f0e8eb438d313f343c015 | 4.4M, 58 files | none at root — reference only | Human clothing names per slot/sex (tops/torsos/undershirts/legs/shoes/hair/accessories/masks/props JSON, 28 root entries) — So Real clothing-slot labels for Kiriko/Megami etc. drawable+texture IDs |
| zsoltfrks/fivem-clothing-dumper | repos/fivem-clothing-dumper | 31c14aed733e76feb497374321c45e85f369eed6 | 868K, 64 files | GPL-3.0 | Enumerates every drawable per clothing slot for mp_m/mp_f freemode peds, sample dump_male/dump_female included — authoritative slot→drawable counts schema for the creator/clothing system |
| VIRUXE/rage-cli | repos/rage-cli | e878c41a20fc2b36751e7ff833e57a9ae0c7193d | 7.8M, 181 files | Unlicense (public domain) | Rust CLI/library for RPF/RSC7: ytd/ydr/ydd/yft/ymt/ytyp/ymap/ybn/ynv/ynd, navmesh + path nodes, LOD lights, manifests, CodeWalker XML round-trip — map cells, props, collision, ped nav, traffic nodes from own-copy files |
| RatPrez/ragekit | repos/ragekit | 9d4110ef0fce900787aaeccb52b67fa5402ff41b | 5.9M, 248 files | MIT | C++20 RAGE format library Legacy+Enhanced (Gen9): models/textures/collision/maps/meta-PSO/audio/RPF, ytyp/ymap archetypes, MLO rooms/portals/entity sets, car generators, occluders — streaming/LOD + interior system reference |
| kkMihai/fivem_conflicttool | repos/fivem_conflicttool | b75bd5a787fd998f104298d60f9e78ad8050de66 | 24M, 157 files | GPL-3.0 | YMAP/YTYP/YBN/YDR conflict scan/resolve, in-game YMAP editor, collision surface material + flags list — prop placement dedupe and surface-type table for ground/collision |
| iLLeniumStudios/illenium-appearance | repos/illenium-appearance | 4634a61336d9c7f1c10598ab065acf65db974813 | 4.1M, 210 files | MIT | Full ped appearance/clothing creator (client/game customization, thumbnails, SQL outfits) — clothing slots 0-11, props, hair/face overlays UI+data model for So Real creator dials |
| overextended/ox_lib | repos/ox_lib | 7c496276d67143b61a575618d5ab52863ee24768 | 8.4M, 389 files | LGPL-3.0 | FiveM library: UI/menus, zones, callbacks, vehicle/ped helpers — interaction zones, prompts, radial/menu patterns for eat/sleep/interact/drive world actions |
| qbcore-framework/qb-core | repos/qb-core | 9b3cddcce93e5e12cbcf6b47b866b687d32ac7bf | 1.2M, 107 files | GPL-3.0 | Framework core: player/job/money/vehicle ownership data model — civilian-life/job/economy schema reference |
| esx-framework/esx_core | repos/esx_core | 03c3fc7cf41c91663d24b55b7989bc12e39ebc98 | 12M, 677 files | none at root — reference only | ESX framework core + SQL — second framework reference for jobs/inventory/vehicles, compare against QBCore before adopting any schema |

.git kept in all 12 (largest 12M in fivem_conflicttool; total stack 103M, no prune needed yet).

## Already held elsewhere (not duplicated)

- Sollumz + CodeWalker: `~/workspace/so-real-ground-v62/tools/` — Sollumz @
  7a349a075f8558a7253219981f7b14a6ca4ed2b9, CodeWalker @
  485d56bec00262ed7fa472261cce7bbc6202b96e (CodeWalker remote HEAD is identical,
  no update). YDR/YDD/YFT/YBN/YTYP/YCD/YMAP import-export, RPF explore, placement.
- SixNG, vicerpf, gta6-explorer, openRAGE: `~/workspace/gta6-source-pull-dec20/tools/`
  per task/v62 doc. Remote HEADs checked Dec 30 differ from a Dec 20 pull, so
  updates exist: SixNG remote 8c78027fff030427d07b541190fae4183673de1c,
  vicerpf remote 9f7949748efa28a86fc17c6960b224caed61e805,
  Two-Play/openRAGE remote 4fd7d33183c536e9f38ab3801b204bd0194d2d62.
  Updating them is in the pending-approval list below.

## Pending owner go-ahead to clone (remote HEAD verified Dec 30, not pulled)

Halted by the execution-risk check named above. In priority order:

1. DurtyFree/gta-v-data-dumps @ b65684e00f689fdec405c5f1055322c802d3c895 —
   the big data layer: animDicts (20,179 dicts / 269,414 clips), movement
   clipsets, scenarios, peds, pedComponentVariations (clothing), vehicles +
   handlings + mod kits, IPLs, MLO interiors, object locations, vehicle nav
   nodes, particle effects. No license file stated — reference/data use.
   Wires: animations, clothing slots, traffic/vehicles, peds, props, interiors.
2. Atlantic1929/LeonidaWalker @ 599893fe46ef30ebe2971fb20b015b53234a65f7 —
   GTA VI map streaming in 3D with LODs/interiors. Wires: Leonida map cells/LOD.
3. leonidaforge/leonida-forge @ 3071e445c252e82e198fb74ccdf169ca802e6a42 —
   RPF9 explorer, animation viewer, world viewer (GPL-3.0 per docs).
4. DesignWithTommy/6to5m @ 5d62e745bb4413d7f21923b23c713b6651728868 —
   GTA VI to GTA V/FiveM converter (GPL-3.0): ydr/ytd/ybn/ymap/ytyp streaming
   resources, LOD/SLOD split. Tool only, works on owner's own copy.
5. ragetools/openrage @ 5f5c0d5dd4e38c6938434a289377b9694ededafc — multi-game
   RAGE editor GTA VI/V/RDR2 (MIT per index).
6. Ahmet-Dedeler/awesome-gta6-reverse-engineering @
   dcad7cc030e7d390ada18b6e27b0b6fd977065c6 — curated GTA VI tool index.
7. fbritoferreira/gta6 @ 79416f554b6412a4438cdbde24302a6b7cd28945 — open
   Leonida map JSON/places. Watch size (map tiles/images), sparse if needed.
8. lmdatech/gta6-leonida-atlas @ 61b9e7fe7bdba8bc14e2e090cf8a3e9aecdf1822 —
   Leonida atlas, 5,862 places, AGPL-3.0. Watch size.
9. breadbbbb/rpf9-explorer @ cab9bb6ebe6d46fec6ac90ee5004bdd8cfd9e31a and
   TheoBIET/OpenVI @ 015394dd6b3264337bd38309b1f2b24510648945 — RPF9 explorers.
10. Acc-Off/EmotePreviewer @ 8fe4f0d1cd86fabb18c443f800b5035069a5c946 —
    animation/emote preview from own GTA V install, YCD decode reference.
11. citizenfx/fivem @ 7ed0acb05ce13a581b6b244ccddee724dfe4a9ea — full FiveM
    source, huge; sparse/shallow only (natives + server data already pulled
    above cover the So Real wiring need).
12. Updates to held SixNG / vicerpf / openRAGE / Sollumz (remote HEADs above).

## Wiring map (what lands where in So Real)

- Clothing slots/creator: v-clothingnames + fivem-clothing-dumper +
  illenium-appearance (+ Durty pedComponentVariations pending).
- Animations/clips: citizenfx-natives PED/TASK natives + Sollumz YCD (held)
  (+ Durty animDicts/clipsets/scenarios + EmotePreviewer pending).
- Peds/traffic/vehicles: natives VEHICLE/PED + qb-core/esx vehicle/job schemas
  (+ Durty vehicles/handlings/nav nodes pending).
- Map cells/props/LOD/streaming: cfx-server-data mapmanager + rage-cli +
  ragekit ymap/ytyp/occluders/car-generators + fivem_conflicttool surfaces
  (+ LeonidaWalker/6to5m/atlas pending).
- Interact/world actions: ox_lib zones/menus + natives INTERIOR/ENTITY.

— Muse Fringe
