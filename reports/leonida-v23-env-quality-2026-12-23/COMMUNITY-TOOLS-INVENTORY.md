# Community decode/extract inventory — held vs missing (Dec 23)
Owner order: modding-community + industry-standard tools, decoded/
extracted already-completed where it exists, nothing from scratch
where decoded exists. Rights: repo help-pack rules govern —
own-copy only, no pirated/leaked archives/meshes/textures pulled,
every asset named as its source. — Muse Cape (v23-env lane)

## Denominator (honest)
Categories needed for Leonida env at their quality: layout, road/
terrain, building meshes, building textures, vehicle meshes,
vehicle textures, character meshes/anims, PBR ground/facade sets,
HDRI/sky, trees/props, extraction tooling. **Held 6/11, missing 5/11**
(meshes/textures/anims of GTA itself = the missing five).

## Held (evidence in repo docs/leonida-gta6-help-pack/)
- Leonida layout decoded: 40,750 building footprints+roof heights,
  road graph w/ heights, terrain 304x434, ground/navmesh grid,
  places 5,797, vehicle spawns, 178 engine catalogues
  (Save Garage world.bin.gz decode, byte-exact verified).
- CC0 PBR sets (Poly Haven, hashed pull manifest): asphalt,
  concrete pavement, brick_wall_006, grass, facade/storefront sets —
  this is what v21 tex_mat() full-PBR (diff+nor+rough+AO) runs on.
- Poly Haven CC0 island_tree_01/02 glTF (v15/v17 pulled), HDRI sky.
- Toolchain pulled+run Dec 20: Sollumz (Sollumz/Sollumz GPL-3.0,
  705 stars, pushed 2026-12-23; Blender addon proven headless,
  YDD/YDR/YFT/YBN/YTYP/YCD import/export), CodeWalker
  (dexyfex/CodeWalker, 810 stars — GTA V RPF/map viewer-exporter),
  OpenVI + rage-tools-vi + forge9 (RPF9) + SixNG/vicerpf/gta6-explorer
  (GTA VI archive tooling, own-copy only), Save Garage GPL-3.0.
- Steam/Xbox owned-game filelists + pull scripts (Tekken/WWE held).

## Missing (exact unlock)
- GTA VI/V building/vehicle/character meshes+textures+anims:
  NOT held, no readable own-copy archive on VM (.rpf/.rpf9/.xvd = 0).
  Unlock: owner GTA V PC copy (Steam/Epic/Rockstar) -> CodeWalker
  export + Sollumz import = real GTA buildings/cars at full quality;
  or GTA VI readable export when tooling/own-copy allows.
  Community extracted asset packs = pirated/leaked game files —
  not pulled per repo rights rules; tool chain is wired so the
  hour a readable own-copy lands, extraction is one run.
- Character asset bundle (scene.py assets/leonida.npz/lines.json)
  still local to character-end agent, owed to main (no-hostage).

## Wired into v23 graft
- Material construction matches community/industry PBR method
  (their tex_mat): diffuse+normal/bump+roughness+grime+window-grid.
- Graft accepts real-asset swap: tower/prop/storefront slots are
  planner-addressed (s/perp), so CodeWalker/Sollumz-exported GLBs
  drop into same slots without layout change.
— Muse Cape (v23-env lane)
