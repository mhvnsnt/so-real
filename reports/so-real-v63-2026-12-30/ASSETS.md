# So Real v63 lane B — real asset pull (Poly Haven CC0) — Muse Fringe

Date 2026-12-30. Owner: continue upgrade, no procedural/Lego, restore exact
quality (wet reflections, real sidewalks/plants/trees/sky/water/glass,
GTA6 level), big complete, no shortcut. Lane B = real assets only; scene
wiring is the scene lane. Nothing here is hand-built or procedural.

## Verified totals
- 244 files, 763.0 MB total (under the 800 MB cap), 0 failures.
- Every file verified against the official Poly Haven API
  (`api.polyhaven.com/files/<slug>`): size + MD5 match, SHA256 recorded.
- Full per-file record: `manifest.json` (slug, kind, res, path, source URL,
  size, API MD5, md5_ok/size_ok, SHA256). Re-pull/verify: `pull_v63.py`
  (idempotent, skips verified files).
- All 25 glTF models: every buffer/image reference resolves on disk
  (0 missing refs). All 4K texture diffuse maps measured 4096x4096.
- License: Poly Haven CC0 for every asset below.

## Defect this lane answers
v62 background buildings = slab + shader window-grid. Fix material is now
in hand: two real modular facade kits with real window/trim geometry
(147 and 192 meshes) plus 9 scanned 4K facade PBR sets, so background
buildings stop being flat slabs with a painted grid. Megami face shadow is
a scene-lighting item; the 4K pure-sky HDRI below is the real sky/reflection
source to pair with the existing face fill, not a substitute for fixing it.

## Modular facade / building kits (glTF, 2K textures)
| slug | path | size | notes |
|---|---|---|---|
| modular_urban_apartments_facade | models/modular_urban_apartments_facade/modular_urban_apartments_facade_2k.gltf | 41.4 MB | HERO kit, Hidden Alley collection, 147 meshes/nodes, 5 materials, 12 images. Real apartment facade modules: windows, trim, plaster. Primary slab/window-grid replacement. |
| modular_factory_facade | models/modular_factory_facade/modular_factory_facade_2k.gltf | 49.6 MB | 192 meshes/nodes, 6 materials, 16 images. Industrial/storefront-side facade modules. |
| modular_fire_escape | models/modular_fire_escape/modular_fire_escape_2k.gltf | 16.8 MB | Real fire-escape modules for facade dressing. |
| rollershutter_door | models/rollershutter_door/rollershutter_door_2k.gltf | 8.7 MB | Storefront shutter door, real geometry. |

## Facade PBR texture sets (4K hero, diff/nor_gl/rough/AO jpg)
Physical tile = Poly Haven dimensions; use as UV tile size in metres so
bricks/plaster read at real scale (v62 physical-UV rule).
| slug | path | size | tile | use |
|---|---|---|---|---|
| blue_plaster_weathered | textures/blue_plaster_weathered/ | 34.8 MB | 2.0 m | Miami blue plaster, upgrade of the 2K set already in scene |
| beige_wall_001 | textures/beige_wall_001/ | 9.2 MB | 3.0 m | warm beige plaster |
| plastered_wall_04 | textures/plastered_wall_04/ | 19.5 MB | 3.2 m | plaster, upgrade of 2K set already in scene |
| brick_wall_006 | textures/brick_wall_006/ | 40.5 MB | 3.0 m | outdoor brick, upgrade of 2K set already in scene |
| brick_wall_003 | textures/brick_wall_003/ | 36.2 MB | 4.0 m | clean brick |
| painted_brick | textures/painted_brick/ | 42.9 MB | 1.8 m | painted brick, storefront band |
| concrete_wall_008 | textures/concrete_wall_008/ | 35.4 MB | 2.71 m | concrete, upgrade of 2K set already in scene |
| concrete_wall_003 | textures/concrete_wall_003/ | 14.5 MB | 3.0 m | dirty concrete/plaster |
| factory_wall | textures/factory_wall/ | 16.7 MB | 3.0 m | clean metal factory/storefront wall |

2K support sets (diff/nor_gl/rough/AO):
| slug | path | size | tile | use |
|---|---|---|---|---|
| painted_metal_shutter | textures/painted_metal_shutter/ | 9.0 MB | 2.0 m | storefront shutter |
| clay_roof_tiles_02 | textures/clay_roof_tiles_02/ | 10.4 MB | 2.5 m | real clay roof, replaces gravel-card roofs where pitched |
| palm_bark | textures/palm_bark/ | 12.4 MB | — | real scanned palm trunk bark (see palm gap below) |

## Trees / plants (glTF, 2K textures, real scanned/modelled)
| slug | path | size | notes |
|---|---|---|---|
| island_tree_01 | models/island_tree_01/island_tree_01_2k.gltf | 79.8 MB | scanned island tree, 3 materials (trunk/branches/leaves+alpha) |
| island_tree_02 | models/island_tree_02/island_tree_02_2k.gltf | 59.2 MB | second island tree variant |
| shrub_01 / shrub_02 / shrub_03 | models/shrub_0{1,2,3}/ | 10.8 / 4.8 / 4.5 MB | real shrubs for sidewalk planters/edges |
| grass_bermuda_01 | models/grass_bermuda_01/ | 4.8 MB | bermuda grass clumps, 21 meshes |
| fern_02 | models/fern_02/ | 3.4 MB | fern |
| pachira_aquatica_01 | models/pachira_aquatica_01/ | 12.4 MB | tropical money tree, planter use |
| calathea_orbifolia_01 | models/calathea_orbifolia_01/ | 5.7 MB | tropical broad-leaf plant |
| planter_box_01 | models/planter_box_01/ | 8.0 MB | real planter box to hold the above |

## Street props (glTF, 2K textures)
| slug | path | size |
|---|---|---|
| fire_hydrant | models/fire_hydrant/fire_hydrant_2k.gltf | 14.7 MB |
| metal_trash_can | models/metal_trash_can/ | 17.5 MB |
| street_lamp_01 / street_lamp_02 | models/street_lamp_0{1,2}/ | 5.9 / 5.1 MB |
| modular_street_seating | models/modular_street_seating/ | 26.4 MB |
| painted_wooden_bench | models/painted_wooden_bench/ | 8.0 MB |
| exterior_aircon_unit | models/exterior_aircon_unit/ | 25.4 MB |
| concrete_road_barrier | models/concrete_road_barrier/ | 11.0 MB |
| water_manhole_cover | models/water_manhole_cover/ | 8.0 MB |
| modular_electricity_poles | models/modular_electricity_poles/ | 25.9 MB |
| outdoor_table_chair_set_01 | models/outdoor_table_chair_set_01/ | 3.2 MB |

## Sky / glass / water
- `hdri/kloofendal_48d_partly_cloudy_puresky_4k.hdr` (20.7 MB): real
  photographed pure sky, 4K upgrade of the 2K sky already in scene; this is
  what wet ground, glass and car paint reflect. Pure-sky version = no
  ground/terrain baked into reflections.
- `materials/glass_water_materials.json`: physical material DATA only.
  Poly Haven has NO glass/water/ocean/pool/window texture (879 textures
  searched 2026-12-30) — stated plain, nothing faked. File carries glass
  IOR 1.52 / water IOR 1.333 Principled values for the real pane geometry
  in the facade kits, plus the approved v62 wet asphalt/sidewalk values
  exact (coat, rough_scale, macro-wet) so wet reflections restore exact,
  never mirror-black, no rectangular puddle boxes.

## Gaps, plain (catalog-searched, not skipped)
- Palm tree model: Poly Haven has none (522 models searched). Pulled real
  scanned `palm_bark` 2K PBR + island trees + tropical plants instead.
  A real palm still needs another approved CC0 source; do not hand-build
  one and call it real.
- Awning / signage / neon sign models: none in the Poly Haven catalog.
  Storefront dressing in hand = rollershutter_door, painted_metal_shutter,
  factory_wall, painted_brick, modular_factory_facade. Existing extruded
  neon from v35 stays the signage until a real source is approved.
- Glass/water textures: none exist on Poly Haven (above).

## Integration notes for the scene lane
- glTF import: Blender `bpy.ops.import_scene.gltf`; textures resolve from
  each model's `textures/` subfolder as shipped. Leaf alpha is in the
  shipped maps; keep alpha blend/clip on leaves, never flat cards added.
- Facade kits are modules: instance/tile them along real footprints,
  keep real window geometry; retire `add_window_grid` shader grid on any
  building that gets a kit. 4K PBR sets are for remaining footprint
  buildings at physical UV tile (table above).
- Ground stays v62 exact: 4K scanned asphalt_02/concrete_pavement_02,
  wet coat/macro values in the materials json. This lane did not touch
  the scene, characters, walks, or collision.
- Budget note: island_tree_03 (97.6 MB), jacaranda_tree (229.6 MB) and
  tree_small_02 (115.3 MB) were measured and left out to stay under
  800 MB; pull later only if the cap is raised.

— Muse Fringe
