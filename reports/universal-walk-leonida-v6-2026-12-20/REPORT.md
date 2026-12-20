# Universal walk Leonida v6 — targeted walks, drawn-mesh floor, pulled env (2026-12-20)

Owner verdict on v5: walks broken/untargeted, textures/buildings/ground/cars
hand-tooled procedural, feet ankle-deep. All three fixed at root cause.

## Walks — targeted, exact own-rig
- Kiriko: CMU/Dani delta retarget (untargeted, v5) REPLACED with her own
  shipped KirikoWalk clip extracted from kiriko-tattooed.glb (32f @24fps,
  246-bone rig), applied exact like AdriWalk. Hip location from clip.
  Hand-authored root dip removed.
- Adri: shipped AdriWalk exact (unchanged).
- Measured: Kiriko cycle 1.35m, 111spm, foot swing 766mm, step width
  193mm, hip sway 83mm, arm swing 339mm. Adri cycle 1.45m, 103spm,
  foot swing 566mm, step width 265mm, hip sway 68mm, arm swing 209mm.
  Individual by body type, phases offset, facing==velocity, camera front.

## Feet — drawn-mesh ground collision
- Root cause measured: data surface_z 2.354m vs DRAWN sidewalk top
  2.51m. Gate passed against data while soles sat ~156mm under drawn slab.
- Fix: BVH raycast against drawn road/sidewalk/curb meshes at the lowest
  sole vertex (all verts, no ::2 sampling), clamp to drawn+4mm.
  FLOORGATE 24/24 frames both girls, sole_clear +4.0mm, clamp 150-196mm.
  Contact shadows eye-checked, ankles clear.

## Environment — pulled, not hand-tooled
- Authored box cars/palms/lamps DELETED.
- Covered Car (Poly Haven CC0, scanned model) parked at curb x2.
- Modular Urban Apartments Facade (Poly Haven CC0 kit) hero frontage:
  real door/window/trim geometry modules across/behind sidewalk.
- Painted wooden bench + planter boxes (Poly Haven CC0, held) on sidewalk.
- Ground/building textures: Poly Haven CC0 PBR (asphalt_02,
  brushed_concrete, brick_pavement_02, gravel, concrete_tile_facade)
  replacing authored tex/*.png. Leonida footprints/roads/ground layout
  from held Save Garage data (real layout, labelled).
- Plain limit: no GTA VI car/building meshes/textures/engine held in
  save files; pulled CC0 real assets + real Leonida layout, none
  claimed as GTA assets.

## Gates
- HAIRGATE Adri root offset error 0.0mm every frame (source-exact seat).
- SELFCOLL physics-asset colliders (hip ellipsoid fitted 64.4cm hip,
  thigh capsules r128mm from 80.6cm thigh): Kiriko min clear +2.1mm
  max push 0.44rad, Adri +2.2mm / 0.32rad, 24/24 frames, no pose lift.
  (v5 BVH gate measured hand points inside own arm mesh — replaced.)
- Video 2.0s, 640x360, 12fps native, 24 real frames, Cycles 8 samples
  + nlmeans denoise. sha256 bffe5833...

## Defects plain
- Cycles grain remains after denoise; 2s cut short (render ~90s/frame
  under shared-VM throttle).
- Background Leonida footprint buildings still flat-tinted boxes behind
  hero facade; facade modules partially occluded.
- Kiriko arms wing out from self-collision push on some frames.
- Covered cars parked only, no moving traffic; no voice.
- Save Garage source files swept off disk mid-lane (land.webp,
  ground.bin.gz); scene now falls back to road-surface + grass PBR,
  files verified in repo before sweep per standing rule.
- XXXSL not landed (repo over quota).

Next: longer/higher-sample render when VM free; facade span full
background; per-side self-collision push to reduce arm wing; moving
pulled vehicle; Pond/Megami/Eirie walk scenes.
