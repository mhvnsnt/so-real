# So Real in Leonida v4 — live world (2026-12-17)

Video: so-real-leonida-v4.mp4 (12.0 s, 144 frames, 960x540, native
12 fps, every frame really rendered, no interpolation/upscale).
sha256 in MANIFEST.json. Eye-checked contact sheet + stills.

## What is live now (on top of v3 real Leonida data)
- Traffic: 8 cars driving both lanes of the real road heading past
  Pond (right-hand lanes at ±2.6 m, true car size 4.8x1.9 m), each
  with target speed 7.5-8.5 m/s, acceleration/braking limits,
  following spacing (measured minimum same-lane gap 6.52 m, no
  overlap), brake lights that light up when braking, headlights,
  rolling wheels, wheels on the road surface height from the real
  ground grid + road graph. 6 more parked cars aligned at the kerb.
- Traffic lights: 2 signals (one per direction) on a 12 s cycle
  (green/yellow/red, offset per direction); cars brake to the stop
  line on yellow/red and pull away on green. Cars also brake for
  the pedestrian crossing the road.
- Pedestrians: Pond (bob default, 1.75 m) walks the sidewalk 9 m,
  then waves; 4 more pedestrians using the same real held Pond
  model (linked clones, heights 1.64-1.72 m — placeholder casting,
  same bikini/bob, labelled as such): one walks toward camera on
  the far sidewalk, one stands looking at a phone then walks off,
  one waves from the sidewalk, one crosses the street between the
  lanes while traffic brakes. All gait/arm-swing/head movement,
  feet ground-clamped from a measured boot-sole-vs-gait-phase
  table (exact boot mesh): sampled sole clearance Pond
  +0.009..+0.030 m, pedestrians +0.001..+0.025 m — on the surface,
  no clipping under it, no floating. Building clearance on Pond's
  path minimum 9.96 m.
- Held catalogues wired: places.json — 67 real place points within
  260 m (nearest: ATM 18 m, bus stop 25 m, gas station 39 m);
  nearest 14 shown as orange POI pins at their real coordinates.
  places-vehicles.json — nearest vehicle spawn is a van point
  60 m away (logged; parked cars here are kerb-aligned instead).
- Day ambience kept from v3: sun + passing-cloud dimming, wind
  gusts, 24 falling leaves landing on the surface, palm sway,
  gravity beach ball bounce/roll, real building footprints/
  heights (1,182 buildings, 7,334 quads in crop), real land
  colours, road/sidewalk ribbons at true metre scale.

## Plain GTA limit (unchanged, established)
Save Garage holds NO RAGE engine, GTA VI meshes/textures, GTA
animation clips or Euphoria. Held and wired: real Leonida ground
grid, road graph + heights, building footprints/heights, land
colours, place/vehicle catalogues. Cars, pedestrians, traffic
lights, animation and physics here are our stack driven by that
real world data — the machinima method, not the console engine.
Nothing here is claimed as GTA's own animation/physics.

## Defects, plain, eye-checked
- Pedestrians are Pond clones (same face/bikini/bob, different
  heights) — placeholder casting until other held girls are wired
  at light enough cost. The waving pedestrian's raised arm reads
  weak at this camera distance; phone is a pose, no phone prop.
- Cars are boxy authored bodies (not GTA vehicle meshes), cabin
  slab, headlight bar too plain; no steering/turning traffic yet
  (straight road only), no cross-traffic at a junction.
- Shadows were turned off for the final render (Eevee shadow
  rendering OOM-killed repeatedly under parallel load); contact
  is measured, but grounding reads flatter without cast shadows.
- Elevated road ribbons still cross the top of frame in the
  distance; buildings are footprint boxes with facade textures,
  no interiors. Gait stride still exaggerated at peak.
- Camera stays wide to keep traffic + pedestrians in frame, so
  Pond is smaller than v3; no head/feet cropping.

## Next ranked
1. Godot runtime Leonida streaming with this ground controller +
   traffic/pedestrian loops as live systems (playable, not video).
2. Distinct pedestrian casting from held girls (Kiriko/Adri/
   Megami etc.) with outfit/hair variation, phone prop, IK feet.
3. Junction with turning traffic + cross street from road graph;
   real vehicle-catalogue spawns at their coordinates.
4. Shadows back on (chunked render) + day/night cycle.
5. Mocap/Rigify walk retarget + cloth lane merged in-world.
