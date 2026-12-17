# So Real in Leonida — GTA VI / Save Garage base wired (2026-12-17)

Video: so-real-leonida.mp4 (5.4 s, 960x540, native 12 fps frames,
no interpolation/upscale blur). sha256 in MANIFEST.json.

## What is wired
- Real Leonida world data decoded from held Save Garage source
  (ui/map/world.bin.gz): terrain height grid 304x434 / 57,910
  vertices, 40,750 building boxes from real footprints with true
  roof heights, full road graph with heights (motorways/main/
  streets/service/rail/tracks), coastline, county borders.
- Aerial beat: whole south Leonida / Vice City fly-in built from
  that data in Blender (work/scene.py, work/decode.py).
- Street beat: Pond (mid-back bob default, bikini, boots) standing
  on a real Vice City road point (-1042,-890, z 2.5, 18 m building
  clearance) inside the real building/road layout, camera orbit.
- Inventory of everything else held (places 5,797 points/76 cats,
  ground/navmesh grid, vehicle/wardrobe/body-slider catalogues,
  user save garages/vehicles) in INVENTORY.md — those drive set
  locations, props and spawn heights next.

## Plain limits / defects, eye-checked
- This is NOT GTA VI's engine. Save Garage holds no RAGE engine,
  no Leonida meshes/textures, no GTA character animations or
  Euphoria physics; those are only in the console game files and
  cannot come out of a save. Base = real Leonida layout data +
  our renderer/models/cloth/animation stack (machinima method).
- Buildings are footprint/height boxes, no facades/windows/props;
  aerial render grey Workbench, street Eevee; Pond T-pose in this
  proof (idle action not applied), road surface flat grey, no
  traffic/pedestrians/weather yet.
- Next ranked: Godot runtime Leonida streaming + ground-grid
  collision, land.webp ground texture, facades/props from place
  categories, Pond alive animation in-world, traffic on road
  graph, day/night.
