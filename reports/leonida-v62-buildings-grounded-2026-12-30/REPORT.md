# v62 buildings grounded — root-cause fix

Owner: buildings looked like floating broken textures/cutouts, not actual
buildings. Root causes found in v59-v61 graft and fixed:

1. Kit module origin is corner-bottom (x -3..0, z 0..3, front -Y in
   Blender import), v59 placed modules as if centre-origin: every module
   shifted 1.5m along the wall and 1.5m up = floating cutouts, corner
   gaps, broken seams. v62 places by measured bbox centre/bottom with an
   explicit outward basis per wall.
2. hide_render on facade_root empties did not hide their children: old
   facade spans rendered through the new buildings. v62 hides whole trees.
3. Side walls were placed inside the bay loop: 4x duplicated overlapping
   side modules (the 7,440 count). Real count now logged honestly.
4. Solid core sat 0.8m behind a zero-thickness wall plane: see-through
   black cutouts around window boxes. Core now 0.26m behind the plane.
5. Building fronts sat 4m behind the sidewalk over bare ground. Front
   face now at perp 12.6 meeting a continuous sidewalk apron, with a
   stone plinth sunk into the ground on every building.
6. Base/dado/cornice/crown were front/back only or missing. Now all four
   sides plus corner piers every floor and crown piers, roof slab with
   overhang. Buildings extended down the street to close the horizon.
7. Neon blades: double-sided copies double-imaged through each other.
   Opaque backing panel between copies, readable basis, smaller text.

Result eye-checked close and wide: 32 actual buildings, 9,724 actual
Poly Haven CC0 2K modules, procedural buildings 0, grounded bases,
solid depth all sides, windows inset with trim, crowns and roofs,
sidewalks meeting fronts, trio/cars/HDRI sky/reflections kept.

Honest gaps: distant horizon ground still reads as a plain tan band
beyond the street end; facade kit is one apartment style repeated
(variety owed); no GTA meshes claimed.

GTA pull registry updated in registry.json: GTA6 layout/roads/places/
GTADB/196 tools + Leonida atlas catalogue; GTA5/FiveM CodeWalker,
Sollumz, vEditor, MLO-Creator, 6to5m converter slots and YMAP/YBN/YDR
format docs; GTA4/SA/VC/3 anchors. Exact missing: extracted GTA6
meshes 0, clips 0, readable .rpf 0, GTA5 PC copy 0, extracted GTA5/4
meshes 0, Dani/Lilith 0, built cities beyond hero street 0.
Not pulled: leaked packs, keys, full copies, 6M/SixM leaked-build
unsigned malware-flagged installer.

— Muse Cape
