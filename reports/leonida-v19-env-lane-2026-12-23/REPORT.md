# Leonida v19 ENV lane — our end of meet-in-the-middle (2026-12-23)

Owner Dec 23: one agent works one end, other agent the other end, meet in
the middle. Their end (landed): v15 env/textured cars/shaders, v16 city/
roads/street furniture, v17 sky/clouds/buildings/ground/cars/pedestrians
(039863c), stance/walk dials pack (987cc29), v18 feminine arm dials
(1e75506). Character/rig/camera/real-asset end is theirs — NOT redone here.
Our end: color/texture/density/traffic/palms/props treatment, horizon
skyline, trees beyond palms, full-2K free-GPU render. Building toward
merged v19 composite = their v18 scene + this graft.

## Env/color gaps in v17/v18 (their own named defects)
- Texture cap crushed/mixed under OOM: v17 mixed 512/384/320 caps across
  frame ranges (cap inconsistency may show), v18 cap 320px — softer than
  2K sources. -> v19_render_colab.py: uniform TEXCAP=2048, SAMPLES>=16,
  OIDN, Colab T4/Oracle free GPU $0, chunk-resume, in-engine Blender.
- Background buildings slab forms + window-grid shader, flat horizon.
  -> 81 skyline towers, 3 depth rings both sides + far-end closure,
  22-105m, saturated facade palette + emissive window grid (no texture
  memory), horizon coverage 316deg from street centre.
- Trees: one island tree, 3 linked duplicates. -> 21 street trees,
  6 species beyond palms (banyan, live oak, sea grape, royal poinciana
  red bloom, mango, gumbo limbo), both sidewalks, crosswalk s=-13.5 clear.
- Color/density (our v14 strength, owner verdict Dec 22): 82 density
  props — 24 saturated awnings, 16 emissive sign blocks, planters,
  benches, bike racks, bus stops; car-paint palette (8 saturated paints)
  for their CarConcept traffic graft.

## Deliverables (this folder)
- v19_env_planner.py — deterministic pure-python plan (seed 20261223),
  (s along-street, perp across-street) frame matching their v16
  _street_box convention. Writes MANIFEST.json.
- v19_env_graft.py — bpy builder; interface for their scene.py:
  `v19_env_graft.build(origin, heading_deg, ground_z=2.53)` after street
  geometry. That one call is the meet-in-the-middle joint.
- gates.py — 11/11 PASS (run Dec 23): HORIZON_CLOSED 316deg,
  SKYLINE_DENSITY 81, SKYLINE_HEIGHT_RANGE 22-105m, TREES_BEYOND_PALMS
  6 species/21 trees, CROSSWALK_CLEAR, COLOR_SATURATION,
  DENSITY_PROPS 82/24/16, TEXCAP_UNIFORM_2K, RENDER_FREE_GPU,
  NO_CHARACTER_TOUCH, DETERMINISTIC.
- v19_render_colab.py — full-2K free-GPU path spec PASS.
- MANIFEST.json — full placement plan (81 towers, 21 trees, 82 props).

Honest state: planner/gates proven locally; graft is compile-checked
bpy code not yet rendered inside their scene (needs their scene.py +
assets, which live in their lane). No render claimed. Skyline/trees are
procedural color treatment on their real-asset street, per owner merge
direction — never claimed as GTA VI material.

## Left to meet in the middle
1. Theirs: call v19_env_graft.build(...) in v19 scene (origin/heading
   from their road frame), owner verdict on v18 arm dials, Adri swing
   tune, Steam no-QR approve + owned extraction, GTA own-copy export
   when readable.
2. Ours next: run merged v19 on free GPU at uniform 2K once graft is
   wired; traffic color graft onto CarConcept paints; interiors/
   storefront depth + day-night lighting variants.
3. Shared: voice (unclaimed), 12fps -> higher fps once GPU render lands.

— Muse Cape (v19-env lane)
