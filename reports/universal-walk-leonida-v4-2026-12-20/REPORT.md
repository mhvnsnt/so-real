# Universal walk Leonida v4 — quality upgrade (2026-12-20)

Owner verdict on v3: grainy, building/car stand-ins flat procedural,
feet ankle-deep in ground, no ground collision, lighting flat.
Order: pull GTA VI save/file environment in, feet planted, upgrade
all quality, show fixed.

## Root cause of ankle-deep feet (measured)
v3 FLOORGATE gated sole clearance against the Save Garage ground grid
(2.35 m at the walk centre) while the DRAWN concrete sidewalk ribbon
top is 2.51 m. Gate passed (+4 mm) while soles sat ~155 mm under the
visible sidewalk. Fix: contact surface = drawn mesh top (asphalt
ribbon z+0.02 inside road, sidewalk ribbon z+0.01 in the 3.5 m band),
maxed with ground grid. Rule added to HAIR_FLOOR_GATE_STANDARD.md.
FLOORGATE/HAIRGATE asserted every frame; frame 1 eye-checked: feet
planted on sidewalk with contact shadows, Adri hair seated on scalp.

## GTA VI material actually pulled in (held save/files)
Real Leonida layout from Save Garage data: building footprints +
true roof heights (map occluders), road graph + heights, 8 m ground/
navmesh grid (ground.bin.gz), land.webp true-scale ground colours,
place/vehicle catalogue coordinates. Plain limit, unchanged: the
save holds no GTA VI car/building meshes, textures, engine or
animations — those are console game files, not in any save. Nothing
here is claimed as a GTA asset; cars/buildings are upgraded authored
geometry on the real Leonida layout, labelled.

## Quality upgrades
- Render: Cycles 12 samples adaptive 0.02 (v3: 4 samples), 640x360
  (v3: 512x288), textures capped 512 (v3: 256), ffmpeg nlmeans
  denoise + contrast/saturation grade in post. No interpolation.
- Textures: new 1024px facade (windows/frames/balcony rails/AC/
  slab shadows), storefront (glass/awning lights), asphalt (aggregate/
  cracks), concrete slabs, roof — authored, on real footprints.
- Cars: grille, head/tail lights, mirrors, spoiler, side skirts,
  lower-roughness paint, bevelled bodies, wheels on surface.
- Lighting: sun 3.2 + Nishita sky 0.55, AgX exposure -0.35, real
  shadows. Walk facing==velocity, individual gaits, hair gate kept.

## Defects plain
- Still Cycles grain before post denoise; 6 fps choppy (shared-VM
  CPU throttle + OOM at 16 samples/1024 textures, measured).
- Cars/buildings authored, not GTA VI meshes (none held in save).
- Facade texture repeats per 12 m tile; palms sparse; no voice.
- Hands not self-collision solved in this scene.
- XXXSL not landed (repo over quota, previously verified).

Next ranked: 1) denoised higher-sample render when VM memory free;
2) real vehicle/building meshes if a legitimate source is pulled;
3) v7 hair colliders + hand self-collision in walk scene;
4) Megami/Pond walk-standard scenes.
