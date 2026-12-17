# So Real in Leonida v3 — ground contact fixed, alive in world (2026-12-17)

Video: so-real-leonida-v3.mp4 (10.0 s, 120 frames, 960x540, native
12 fps, no interpolation/upscale). sha256 in MANIFEST.json.

## Root cause of the v2 ground clipping (owner verdict)
Pond was placed at a guessed z=2.1 m. The real data at her spot
(-1042,-890): walkable ground grid street level 2.31 m, road graph
height 2.5 m, drawn asphalt 2.59 m. Her boots sat ~0.49 m under the
street. Three layers disagreed and none of them drove her height.

## Fix: ground controller from held GTA data
- Decoded the real 8 m walkable ground grid (ground.bin.gz, SGGR v2,
  1552x2237 cells) the same way Save Garage engine/teleport.py does;
  bilinear street-level height anywhere in Leonida.
- Road surface from the real road graph (nearest segment, height
  interpolated along it, +0.02 asphalt skin; sidewalk +0.01).
- Contact surface = max(ground grid, road surface). At Pond's start:
  grid 2.312, road 2.52, surface 2.52 m.
- Feet IK ground clamp every frame: pose first, evaluate the actual
  boot mesh, shift root so the stance boot sole sits exactly on the
  surface. Measured sole clearance min/max 0.004/0.004 m over all
  120 frames. No clipping, no floating.
- Capsule-vs-building collision clearance logged every frame:
  minimum 15.0 m on her road path (she never leaves the street).

## Alive in world + physics/weather wired
- Pond (bob default, 1.75 m) idles, walks 6 m along the real road
  heading toward (-1024,-848), stops: gait cycle 1.3 m, thigh/shin/
  foot, opposite arm swing, finger curl, hip bob, spine counter-sway,
  breathing, head look-around, blink/smile/gaze morphs (her own keys).
- Gravity 9.81: beach ball drops, bounces (restitution 0.72),
  friction, rolls to rest on the surface; 36 wind-blown leaves fall
  with drag, flutter, land on the surface and stop.
- Wind gust field drives leaves, ball drift and palm frond sway.
- Weather: passing cloud dims sun 3.2->1.5 and sky mid-clip.
- Traffic: car drives the opposite lane on the real road graph at
  7 m/s, wheels on the surface, rolling rotation.

## Plain limits / defects, eye-checked
- NOT GTA VI's engine/animations/physics binaries: Save Garage holds
  no RAGE engine, Leonida meshes/textures, GTA animation clips or
  Euphoria. Held and wired: real ground grid, road graph+heights,
  building footprints/heights, land colours, place/vehicle/wardrobe
  catalogues. Animation/physics here are our stack (procedural gait
  on her own rig, semi-implicit gravity/contact/wind) driven by that
  real world data — the machinima method, not the console engine.
- Gait stride is exaggerated/lunge-like at peak; arms swing but
  hands stay open-ish; no cloth sim in this lane (bikini is shell-fit
  skinned, follows body, no string physics here).
- Camera passes close at ~8 s (head/feet crop for a few frames) and
  ends behind her; passing car briefly blocks the view at ~2.5 s.
- Ball renders pale peach, leaves read as small green cards up close.
- Buildings remain footprint boxes with authored facade textures at
  true metre scale; no interiors/pedestrians yet.
- Next ranked: Godot runtime Leonida streaming with this ground
  controller as character collision, mocap/Rigify walk retarget,
  cloth lane merged in-world, traffic/pedestrian loops, day/night.
