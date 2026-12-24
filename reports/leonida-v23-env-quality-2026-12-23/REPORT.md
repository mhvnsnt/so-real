# Leonida v23 env quality-match merge (Dec 23)
Owner: merge our stuff cleanly at other agent's detail/quality
level — theirs rising, match it, no lower-detail graft.
— Muse Cape (v23-env lane)

## Their v21 standard (studied scene.py 2154 lines)
Full PBR tex_mat (diffuse+normal+roughness+AO sibling maps,
normal_strength 1.15-1.6), add_window_grid shader (3m cells, dark
reflective glass rough 0.07, 12% warm lit, centre mullion),
add_grime noise multiply, coat glass storefront (coat 1/0.06),
wet asphalt coat sheen, HDRI cloudy sky, segmented curb/gutter/
drain/tactile geometry, pulled CC0 island_tree, CARSHADER clearcoat.

## Audit: our v19/v22 below standard
Flat Principled palette colors (no texture/bump/grime), cube towers
+ emissive window blocks (flat slabs), ico-sphere canopy x1/tree,
emissive sign blocks (no typography), box props, no bevels.
Verdict: layout/density/color right, detail/materials below.

## v23 upgrade (same layout, quality-matched)
- Facade material: brick node + noise grime + bump + window-grid
  shader (3m cells, glass rough 0.07, lit cells) + roughness map
  mix — their construction, procedural maps in graft scope.
- Towers 81: podium, 1-2 setbacks, cornice per tier, parapet,
  269 roof AC, water tanks, antennas, 358 balconies w/ rails,
  wall AC units. Detail parts 858. Flat slabs 0 (gate).
- Trees 21/6 species: planter ring, root flare, 3-seg tapered
  trunk, 139 branches, 189 canopy clusters (7-11/tree) 3-green
  noise-bump materials.
- Props 82: scalloped striped awnings+supports, shrub planters,
  slatted benches, torus bike racks, glass bus stops, signs with
  backing/trim/270 emissive letter bars.
- Storefronts 19: recess, interior glow+shelves, coat glass,
  mullions, transom, kick plate, threshold, door+chrome handle,
  fascia + hanging signs w/ letter bars.
- Bevels on large pieces; car paint = their CARSHADER kept.
- Gates 17/17 PASS (detail/material budgets enforced).

## Community tools (see COMMUNITY-TOOLS-INVENTORY.md)
Held 6/11 categories; GTA meshes/textures/anims missing 5/11,
unlock = readable own-copy GTA V -> CodeWalker+_Sollumz export
into planner-addressed slots. No leaked/pirated assets pulled.

## Proof (eye-checked)
Env-only Cycles CPU 640x360 samples8 no denoise (grain named),
3 angles contact-sheet.jpg: window grid reads on towers, cornice/
setback/balcony detail visible, storefront coat glass + letter-bar
signs + awnings read, multi-cluster trees. Defects: pastel wash
vs their saturated PBR, canopy still blobby vs pulled island_tree,
grain. Build 2.5s / 3371 objects (shared-template meshes; bpy.ops
per-object was >10min, fixed).

## Remaining gap to their level
Real PBR texture maps (theirs Poly Haven 2K) vs procedural nodes;
pulled scanned trees/props vs authored detail; render proof capped
CPU vs their HD cut; character composite still theirs. Next: wire
graft into v22-integrated scene + free-GPU 2K render once asset
bundle lands; swap slots to exported real assets when own-copy held.
— Muse Cape (v23-env lane)
