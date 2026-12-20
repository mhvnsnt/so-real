# So Real — GTA VI / Leonida help pack (Dec 20, 2026)

For the So Real crew. Owner order Dec 20, 2026: So Real is a GTA VI-mod
universe show (God Molecule's Leonida is one part of it), and this crew
has been struggling to get GTA VI cars/world into the show. This pack is
the honest, reusable answer: what we actually hold, where lawful material
comes from, and the exact steps that already worked in the Leonida packs
to put a living Leonida street — buildings, roads, traffic, pedestrians,
weather, light — on screen in Godot and Blender.

Read this first, in plain language:

- **We do not hold GTA VI's cars, buildings, textures, or engine.** Nobody
  on this crew has them, and no lane may claim otherwise. A save file
  cannot give them to us (see table below).
- **We do hold the real Leonida layout**: where every building stands and
  how tall it is, where every road runs and how high it is, ground
  heights, place/vehicle spawn points, and catalogues. That is real game
  data, and it is enough to rebuild Leonida as a living set in our own
  renderer — the machinima method: real map layout, our models, our
  cars (lawful stand-ins, upgraded), our animation/physics/light.
- **GTA VI is the quality standard, not a file source we hold.** Every
  upgrade is judged against "does this look GTA VI-class", never claimed
  as "this is GTA's own mesh/texture/animation".

## Held vs NOT held (exact, do not blur this)

| Thing | Held? | Evidence / where |
|---|---|---|
| Leonida building footprints + true roof heights, 40,750 buildings (8 m grid, max 452 m) | **HELD** | Decoded from held Save Garage source `ui/map/world.bin.gz`; `~/workspace/so-real-leonida/INVENTORY.md`, `work/decode.py` (byte-exact consumption verified) |
| Road graph with heights (motorways 2,043 lines, main 5,950, streets 1,295, service 7,020, rail 34, tracks 3,064) | **HELD** | Same decode; coastline 867 lines, county borders also held |
| Terrain height grid 304×434, 39.06 m step, 57,910 vertices, water mask | **HELD** | `world.bin.gz` decode, INVENTORY.md |
| Walkable ground/navmesh grid, 8 m cells (`ground.bin.gz`, SGGR v2, 1552×2237) — street-level height anywhere | **HELD** | Decoded in so-real-leonida-v3 the same way Save Garage `engine/teleport.py` does |
| Land colours picture 8 m/px (`land.webp`), minimap, gamemap shapes | **HELD** | Save Garage `ui/map/` in `~/workspace/chimera-save-garage/save-garage-src/ui/map/` |
| Places catalogue: 5,797 points, 76 categories, real x/y/z (`places.json`, GTAVIMap data, jeanropke — reuse terms in file header) | **HELD** | Same `ui/map/` folder |
| Vehicle spawn points (`places-vehicles.json`) | **HELD** | Same `ui/map/` folder |
| Engine catalogues (178 modules): vehicles, garages, wardrobe, hairstyles, tattoos, body sliders, weapons, gangs, encounters, collectibles, character looks/NPCs | **HELD** (catalogue data, not meshes) | INVENTORY.md |
| Owner's saves / Save Garage source (GPL-3.0, NotHGM/save-garage), save inventories/backups (sealed, untouched) | **HELD** | INVENTORY.md; repo doc `docs/CHIMERA_SAVE_GARAGE_2026-12-16.md` |
| Cropped, ready-to-render Leonida data: Godot crop 1,891 buildings + 822 road segments (`godot/data/leonida.json`); Blender v4 crop 1,182 buildings / 7,334 quads; v2 crop 1,977 footprints in 1040 m around (-1042,-890) | **HELD** | `~/workspace/god-molecule-leonida-upgrade-dec20b/godot/data/leonida.json` (verified Dec 20: buildings=1891, roads=822); so-real-leonida-v2/v4 REPORT.md |
| CC0 PBR texture sets (Poly Haven) + original facade/storefront/concrete PBR | **HELD** | dec20b `pulls/pull_manifest.json` (hashed), `godot/assets/` |
| GTA VI building/terrain/vehicle/character **meshes** | **NOT HELD** | INVENTORY.md, every Leonida REPORT.md. Never claim, never fake |
| GTA VI **textures** | **NOT HELD** | Same. Facades/roads/ground in our packs are CC0/original, named as such |
| **RAGE engine**, Euphoria physics binaries | **NOT HELD** | Lives only in console game files; a save editor/save cannot contain it |
| GTA **animation clips**, NPC models, car models | **NOT HELD** | Cars/peds in v4 + dec20b are our authored/held-cast stand-ins, labelled |
| GTA solver/physics values | **NOT HELD** | Traffic/ped physics in v4 is our stack driven by real world data |

Rule that follows: if a shot needs a car, building skin, or NPC, it comes
from a lawful source below and is **named as that source** in the report.
"Procedural stand-in" is a defect to upgrade, not a thing to disguise.

## Where lawful material comes from

1. **Held layout data (above)** — the backbone. Source: owner's Save
   Garage material and its map generators; places data from GTAVIMap
   (jeanropke), reuse subject to the terms in the `places.json` header
   and the game's own rights. Keep attribution; do not present layout
   data as our invention, and do not present it as GTA meshes.
2. **Owner's own game copy / save routes** — his Xbox save route edits
   saves (garages, vehicles, outfits, sliders) for in-game/machinima
   capture on the console. That is a *capture* route, not an asset
   extraction route: nothing in the held material extracts meshes or
   textures from the console game files, and **no verified lawful
   extraction route from his console copy into Godot/Blender is
   established in this workspace — label any such claim UNVERIFIED**
   until a lane proves it end-to-end with named tools and terms.
3. **Modding-community decoded/extracted material, own-copy use** —
   only where the material is lawfully obtained for use with a copy the
   owner owns, the community terms allow it, and it is **not
   redistributed in the repo**. GTA-derived meshes/textures must never
   be committed to `mhvnsnt/so-real` or claimed as ours. No specific
   community pack is verified/held in this workspace as of Dec 20 —
   **UNVERIFIED route**: a lane that pulls one must record source,
   terms, hash, and own-copy basis in the registry before use.
4. **CC0 / open-license libraries (the proven route)** — Poly Haven
   CC0 1.0 (official API; dec20b pulled `aerial_grass_rock` 2K
   diffuse/normal_gl/rough/AO and `industrial_sunset_puresky` 2K HDRI,
   hashed in `pulls/pull_manifest.json`; held CC0 reused:
   `asphalt_03`, `brown_mud_03`). Same route for CC0 car models,
   facade/storefront photo sets, palms, props: pull, hash, name the
   license in the registry, wire in. Free only — never present paid
   candidates (owner law Dec 20).
5. **Open-source systems** — see SYSTEMS_REGISTRY.md/.json (Godot MIT;
   TCA Weather MIT, Regolith MPL-2.0, etc. — verify license on clone,
   as the registry itself says).
6. **Our own held cast/models** — Pond/Kiriko/Adri etc. from the so-real
   repo cast, one unique pedestrian per character, no clones as final
   casting (v4 Pond-clone peds are placeholder, labelled).

## How the world goes in — step by step (proven in v1→v4 + dec20b)

Scale law first: **1 unit = 1 metre, everywhere.** World data is already
metres (terrain step 39.0625 m, building grid cell 8 m, `land.webp`
8 m/px, floor height 4.0 m, ground grid cell 8 m). Character heights:
Lucia 1.60 m, Jason 1.85 m (character file), Pond 1.75 m incl. hair.
v1's arbitrary 0.34 scale / 2× height exaggeration is the rejected
"broken extractor look" — never repeat it.

### A. Buildings: footprints → extrude → PBR
1. Decode `world.bin.gz` with `so-real-leonida/work/decode.py`, or reuse
   a crop: Godot `leonida.json` rows are `[x, y, w, d, roof_z, base_z]`
   (e.g. `[122.0, 506.0, 16.0, 16.0, 29.8, -0.2]`); roads rows are
   `[kind, x1, y1, z1, x2, y2, z2]`.
2. Extrude each footprint from base height to true roof height as a
   merged mesh (one draw, not 1,891 nodes). Facade UVs **in metres**
   (v2: 12×12 m tile = 3 floors at 4 m, 4 bays at 3 m) so windows stay
   window-size on every building; storefront band 4 m at street level
   near the hero road (dec20b: storefront only within 300 m and only
   where height > 9 m); pastel Vice tint variation per building; roofs
   get real concrete PBR with correct winding/normals (dec20b fixed
   down-facing roof normals; no emission hacks).
3. PBR from CC0/original sets in `godot/assets/` (facade a/b/c
   diff/emis/nor/rough, storefront, concrete). Use merged-quad metre-UV
   PBR, **not triplanar** on facades/roofs (triplanar = 3× samples,
   slow on CPU/llvmpipe — dec20b perf fix).
4. Flush ground contact: near buildings (dec20b: 616 within the hero
   area) get contact-shadow quads + gradient AO base skirt so nothing
   floats; car contact blobs likewise.

### B. Ground, roads, water: no square seams, wet where it should be
1. Ground height from terrain grid; street height from the ground
   controller (below). Land colours from `land.webp` at exact bounds,
   no stretch (v2).
2. Texture with the **dual-scale anti-tile shader** (dec20b
   `godot/main.gd`): two rotated scales blended by world noise — this
   is the fix for big square tile seams on ground/roads/sidewalks.
   Grass hero set `aerial_grass_rock` + mud blend; roads CC0
   `asphalt_03`, sidewalks concrete. Road widths by kind (v2:
   expressway 22 / A 14 / B-C 10 / service 6 m; sidewalk ribbon +7 m,
   asphalt skin +0.02 m, sidewalk +0.01 m above graph height).
3. Wet look: puddle mask from noise lowers roughness to 0.04 for
   sky/lamp reflection; wetness 0.95 roads / 0.65 sidewalks; near-mirror
   puddle discs merged; reflection probe over hero street.
4. Water: animated specular bay plane, fresnel sunset reflection,
   procedural wave normals (dec20b). Canal/shore foam + probe = next.
5. Grass verges along hero road + curbs, 6,000 instanced wind-swayed
   grass blades (MultiMesh) + bushes (dec20b). Palms currently crossed
   quads — upgrade to instanced frond cards + trunk texture.

### C. Ground controller (the v3 fix — never guess z)
Contact surface = `max(ground grid bilinear height, road surface)`,
road surface = nearest road segment, height interpolated along it,
+0.02 asphalt skin. At Pond's start (-1042,-890): grid 2.312, road
2.52, surface 2.52 m. Feet: pose first, evaluate the actual boot mesh,
shift root so stance sole sits exactly on the surface (v3 measured
0.004/0.004 m over 120 frames; v4 sole clearance +0.001..+0.030 m).
Building-footprint capsule clearance logged every frame. Guessed z is
how v2 buried her boots 0.49 m under the street — banned.

### D. Cars: road graph → traffic lanes (v4 recipe)
1. Pick a real road segment; lane offset ±2.6 m right-hand lanes;
   car size true 4.8×1.9 m (height 1.45 m); wheels on road surface
   height from ground grid + road graph; rolling wheels.
2. Per car: target speed 7.5–8.5 m/s, accel/brake limits, following
   spacing (v4 measured min same-lane gap 6.52 m, no overlap), brake
   lights on braking, headlights. 8 moving + 6 kerb-parked in v4.
3. Traffic lights: 2 signals, 12 s cycle, offset per direction; cars
   brake to stop line on yellow/red, pull away on green, and brake for
   a crossing pedestrian.
4. Parked/spawn placement: use `places-vehicles.json` real spawn
   points (v4 nearest van point 60 m — logged; kerb-aligned used
   instead). Next: real catalogue spawns at their coordinates,
   junction turning traffic + cross street from the graph.
5. Car bodies today are boxy authored stand-ins — named defect.
   Upgrade path: lawful CC0 car models (route 4 above), wheel spin,
   brake-light logic kept. Never call a stand-in a GTA car.

### E. Pedestrians / NPCs: spawn, culling, LOD
1. Spawn from places catalogue points (v4: 67 real points within
   260 m of hero spot; nearest ATM 18 m, bus stop 25 m, gas station
   39 m; nearest 14 shown as POI pins at real coordinates) and
   sidewalk paths along the road graph.
2. One unique held character per pedestrian (owner law; clones are
   placeholder only). Gait/arm-swing/head movement, feet ground-clamped
   per §C, facing == velocity (walk-facing standard,
   `docs/WALK_FACING_CAMERA_STANDARD.md`), natural joint limits.
3. Crowd today: Pond placeholder clones in dec20b — final casting +
   clothing variety is an owner call, not an agent guess.

### F. Light, sky, atmosphere (dec20b recipe — restore before, then upgrade)
- Restore the approved before-grade exactly as the floor, layer
  upgrades on top; an HDRI sky that washed the scene flatter
  (`industrial_sunset_puresky`) was tested and **rejected by eye** —
  procedural sky kept. Judge by eye + gate, not by novelty.
- Sun shadows on (2-split, max distance 300 m, bias 0.08, normal bias
  3.0, blur 1.4), 4 streetlight point lights (cut from 8 for perf),
  sky reflections, glow on (intensity 0.45, strength 0.9, bloom 0.06),
  AgX + saturation/contrast.
- Fog with sun scatter (density 0.0008, sun scatter 0.35, sky affect
  0.55), 64 sunset-lit fbm cloud billboards (MultiMesh, radius
  300–720 m), 8 additive god-ray shafts (subtle in stills — named,
  not hidden; Forward+ volumetrics = next).
- Day ambience (v3/v4): sun + passing-cloud dimming, wind gusts,
  falling leaves landing on the surface, palm sway.

### G. Culling / LOD / streaming settings (as proven; tune, don't guess)
- Camera far 6000 m (dec20b); shadow max distance 300 m.
- Detail radii: storefront band + AO contact skirts within 300 m of
  hero centre; rooftop props only >14 m tall, footprint >6×6 m, cap 90
  (dec20b). POI pins: nearest 14 within 260 m (v4).
- Merge static geometry (buildings, roads, puddles, contact quads);
  MultiMesh for grass (6,000), clouds (64), crowd/props. Facade/roof
  metre-UV PBR instead of triplanar. Omni lights budgeted (4).
- Streaming next step (ranked in v4): Godot runtime Leonida streaming
  crops around camera with the ground controller + traffic/pedestrian
  loops as live systems — playable, not just video. Chunked resumable
  rendering for CPU limits (dec20b: 640×360 halves, 12 fps; re-render
  24 fps 854-wide when machine free). Render settings are CPU limits,
  never presented as final quality.

## Quality gate (every lane, before showing)
1. **Never flatter than before.** Same-frame before/after metrics
   (dec20b `metrics.py`): fail if luminance spread AND saturation both
   drop >3%. dec20b passed at t=3/10/16.7 s (lum_sd, sat, edge density,
   colorfulness all up). Eye check too: roofs lit, ground textured not
   void, sky colour kept, contact shadows read at street level.
2. Buildings flush to ground with contact shadow/AO; nothing floats,
   nothing buried (sole/wheel clearance measured, §C).
3. No big square texture seams (dual-scale shader), no flat void
   ground, no procedural shapes where a real/CC0 asset route exists.
4. Held/not-held honesty in every report: name each asset's source and
   license; stand-ins labelled stand-ins; defects named plainly
   (boxy cars, clone peds, crossed-quad palms, subtle god rays).
5. Movement proof is video; models named on proof; facing == velocity.

## Reusable systems registry
See `SYSTEMS_REGISTRY.md` (human table) and `SYSTEMS_REGISTRY.json`
(machine-readable): system, source, license, where it lives
(workspace/repo), how to wire it, status (held / proven / candidate /
unverified).

## Exact next steps, ranked
1. Land this pack in the repo (placement below) and point every Leonida
   lane at it; stop re-deriving held/not-held per lane.
2. CC0 car models + facade/storefront photo sets pulled, hashed,
   registered (Poly Haven route) — replace boxy cars / stylised window
   grids; window parallax/emissive variety, AC/balcony props.
3. Godot runtime streaming Leonida (crops + ground controller +
   traffic/ped loops live), shadows on, 24 fps re-render when free.
4. Junction turning traffic + cross street; vehicle-catalogue spawns
   at real coordinates; distinct pedestrian casting (owner picks).
5. Forward+ volumetrics for god rays/clouds; canal/shore foam + water
   reflection probe; instanced palm fronds; terrain height variation +
   Leonida Keys causeway (water both sides); rain splash + wetness
   drying (registry design).
6. Any modding-community GTA-material route: prove lawfulness/terms
   first, register as unverified until then, never commit GTA-derived
   assets to the repo.

## Repo placement recommendation (evidence)
`mhvnsnt/so-real` root (checked via `gh api`, Dec 20): `AGENT-PING.md`,
`AGENTS.md`, `HANDOFF.md`, `README.md`, `cast/`, `docs/`, `episodes/`,
`physics/`, `pictures/`, `pipeline/`, `production/`, `reports/`,
`scripts/`. `docs/` holds standards/registries as flat markdown
(`CHIMERA_SAVE_GARAGE_2026-12-16.md`, `GENESIS_ECOSYSTEM_REGISTRY.md`,
`WALK_FACING_CAMERA_STANDARD.md`, …) plus two topic folders
(`genesis_packs/`, `higgsfield-anime-pipeline/`). `reports/` holds dated
per-lane proof packs. This is a multi-file help pack + registry, so it
fits the `docs/` topic-folder convention:
**`docs/leonida-gta6-help-pack/`** containing these files, with a
one-line pointer added to `HANDOFF.md`/`AGENT-PING.md` by the landing
lane. Parent lands it — this pack was written in workspace only, not
pushed.

## Sources read for this pack
- `~/workspace/god-molecule-leonida-upgrade-dec20b/REPORT.md`, `godot/main.gd`, `godot/data/leonida.json`, `pulls/pull_manifest.json`
- `~/workspace/so-real-leonida/INVENTORY.md` + REPORT.md; `so-real-leonida-v2/v3/v4/REPORT.md`; `so-real-leonida-v4/work/scene.py`
- `~/workspace/god-molecule-ep1/upgrade-dec20/SYSTEMS_PULL_REGISTRY.md`, `EXACT_UPGRADES_HANDOFF_DEC20.md`
- `~/memory/topics/so-real-3d-show.md`; AGENTS.md God Molecule pull list
- `gh api repos/mhvnsnt/so-real/contents` + `/contents/docs` (read-only)
