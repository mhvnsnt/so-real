# So Real in Leonida v2 — true scale, textured (2026-12-17)

Video: so-real-leonida-v2.mp4 (6.7 s, 80 frames, 960x540, native 12 fps, no
interpolation/upscale). sha256 in MANIFEST.json.

## What was wrong in v1 (owner verdict: bad exporter/importer look)
- Pond scaled 0.34 arbitrary: GLB sole-to-hair is 4.312 units, so she
  stood 1.47 m — shorter than Lucia (1.60 m). Aerial heights doubled
  (z exaggeration 2x). Buildings one grey Workbench material, no
  facades/windows/storefronts, flat grey ground, guessed road widths,
  T-pose, no props. That is the broken-extractor look he rejected.

## Scale system now (1 Blender unit = 1 metre, metric scene)
- World data is already metres: terrain step 39.0625 m, building grid
  cell 8 m, land.webp 8 m/px (15416 m / 1927 px, 20896 / 2612),
  map3d floorM = 4.0 m per floor, ground grid cell 8 m.
- Pond: 4.312 units -> 1.75 m incl. hair/goggles (head 1.67 m),
  scale 0.40584. GTA heights: Lucia 1.60 m (5'3"), Jason 1.85 m
  (6'1" character file; ID card says 1.90), Andy 1.65, Donnie 1.73.
  Ruler pole beside Pond marks 1.60 / 1.75 / 1.85 m in frame.
- Buildings: 1,977 real footprints + true roof heights in 1040 m
  Vice City crop around (-1042,-890); facade texture tile 12x12 m
  (3 floors at 4 m, 4 bays at 3 m), UVs computed in metres so
  windows stay window-size on every building; storefront band 4 m
  near street; pastel Vice tints per building; roofs textured.
- Roads: real graph, widths expressway 22 / A 14 / B-C 10 / service
  6 m, asphalt lane texture (12 m tile), concrete sidewalks +7 m.
- Ground: real land.webp colours mapped at exact bounds (land,
  sand, water, road colours from the game-derived map), no stretch.
- Props real size: cars 4.8x1.9x1.45 m, palms 7 m, lamps 6 m.
- Pond arms posed down, bob default, bikini + boots, sway/turn.

## Plain limits / defects, eye-checked
- Still NOT GTA VI's engine/meshes/textures: Save Garage holds no
  RAGE engine, Leonida meshes, facade textures, character models or
  animations — only map/save data derived from the game files.
  Facades/storefronts/asphalt here are authored textures at correct
  metre scale on the real footprints, not Rockstar textures.
- Buildings are footprint boxes: no setbacks, balconies are texture,
  no interiors, props sparse, no traffic/pedestrians/weather.
- Pond idle is sway/turn only in this proof; alive animation,
  cloth and personality live in their own lanes and wire in next.
- Next ranked: Godot runtime streaming + ground-grid collision,
  Pond alive in-world, traffic on road graph, day/night, facade
  variety per district, place-category signage.
