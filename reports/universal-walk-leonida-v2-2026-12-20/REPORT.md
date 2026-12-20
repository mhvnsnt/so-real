# Universal walk facing forward + front camera, Leonida (2026-12-20)

Owner order: universal walk facing forward direction, camera correct, all
models; GTA6-level world textures/lighting, no flat procedural.

## Root causes found (measured, eye-checked stills)
1. Facing was aimed empirically at a fixed camera while velocity ran along
   the road perpendicular to facing: crab-walk. Side-by-side offsets were
   placed along travel, so one girl walked ahead of the other.
2. GLB roots import in QUATERNION rotation mode; writing rotation_euler
   without forcing XYZ silently did nothing, so computed yaw never applied
   and models kept source orientation (backs to camera). ROOTDBG gate now
   prints root Y axis + camera/centre every still.
3. Walk centre sat at PERP 5.8 m, inside the 7 m road half-width; moved to
   8.2 m on the sidewalk.

## Fix (standard in WALK_FACING_CAMERA_STANDARD.md, landed docs/)
- Facing == velocity: anatomical front local -Y, yaw = atan2(Dx,-Dy) for
  unit walk direction D; gate dot(facing,velocity)=1.0 printed
  (yaw 156.8 deg for road DIR), asserted in code.
- Side-by-side offsets on perpendicular of travel.
- Camera ahead in front hemisphere (asserted per frame), front 3/4
  tracking backward; faces/talk readable, street/buildings behind them.
- Gait phase from distance/stride-cycle (dist/1.02*2pi), arm swing
  opposite same-side leg, sole height from real ground/road data.
- World: real Leonida layout (footprints/roof heights/road graph/ground
  grid), textured facade/storefront/asphalt/concrete with bump + tint,
  lane dashes, curbs, traffic, palms, lamps. Lighting: Cycles sun +
  Nishita sky, real shadows (Eevee aborts headless here, no EGL context,
  measured). No flat Workbench shading in this proof.

## Video
universal-walk-leonida-v2.mp4, 6.0 s, 512x288, 36 real frames at 6 fps
(every 2nd frame of the 12 fps bake; no interpolation), sha256 bf9c5878...
Eye-checked contact sheet frames 1/19/37/55/71: both girls front-facing,
walking toward camera side by side on sidewalk, shadows on ground,
buildings/road/lane markings behind. Sole clearance sampled bake:
frame1 Kiriko +8.9mm/Adri +9.0mm, frame25 -19.5/+31.5mm, frame49
-4.7/+11.5mm.

## Defects plain
- Cycles 4 samples, no OIDN (memory), heavy grain, mild ffmpeg denoise;
  6 fps choppy. Render OOM-killed twice under shared-memory pressure;
  baked-blend chunked route used.
- Facade texture still pastel/cartoon windows, cars boxy stand-ins
  (pink car visible), palms sparse. No GTA VI meshes/engine are held in
  Save Garage and none are claimed; layout data is real, geometry on it
  is authored stand-in, labelled.
- Kiriko sole dips 19.5 mm at bake frame 25. Hands near hips, not
  self-collision solved in this scene. No voice.
- XXXSL not landed (repo over quota, previously verified).

Next ranked: 1) higher-sample denoised render when memory free;
2) facade/car/palm asset upgrade from held/real sources, no procedural
stand-ins where real assets exist; 3) run walk standard in Pond/Megami/
Eirie scenes; 4) sole-dip gait fix; 5) voice/prosody.
