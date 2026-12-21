# Universal walk Leonida v8 — environment texture quality upgrade (2026-12-20)

Owner verdict on v7: idles better; environment/car/building textures still
dropping in quality, losing texture. Fix that part, idle/walk locked.

## Root cause of the texture quality drop (measured, fixed)
- v7 loaded 1K PBR maps, then `import_glb` scaled EVERY image in the file
  to 512x512 on each import (girls, props, facade), and the render setup
  capped all images to 512 again. Environment textures were effectively
  512px no matter what was pulled. That is the quality drop.
- v8: import cap applies only to newly imported images; girls cap 1024,
  pulled props/facade cap 2048, render cap 2048. Verified in log:
  TEXSIZES [(512,512),(1024,1024),(2048,2048)] — env at full 2K.

## Pulled in (real assets, no hand-tooled substitutes)
- Poly Haven CC0 2K full PBR (Diffuse + nor_gl + Rough + AO, AO newly
  wired into base colour) for asphalt_02, brushed_concrete,
  brick_pavement_02, concrete_tile_facade, gravel_ground_01. Was 1K
  diffuse/normal/rough effectively rendered at 512.
- Modular Urban Apartments Facade kit at 2K textures (was 1K trimmed),
  real door/window/trim geometry across the street.
- Covered car x2 at 2K textures (was 1K). Still covered — reads
  procedural-shaped under the cover, named defect, not hidden.
- New pulled street dressing at 2K: street_lamp_01 x3,
  modular_street_seating, plus held bench/planters.
- Real Leonida layout from held Save Garage data (footprints, roof
  heights, road graph, ground grid) unchanged.
- GTA/OpenVI plain audit unchanged: OpenVI pulled+built Dec 20, archive
  audit 0 readable GTA VI RPF9 archives held; Save Garage holds
  layout/catalogue only, no meshes/textures/animations/engine. No GTA
  asset claimed or faked. Export route ready when own-copy files exist.

## Idle/walk locked standard (unchanged from v6/v7)
- Idle -> walk -> idle, feminine stances (Kiriko contrapposto hand-on-hip,
  Adri bright toe-tap clasp), locked own-rig walks KirikoWalk/AdriWalk.
- Measured: Kiriko 111spm foot swing 748mm step width 192mm; Adri 103spm
  576mm 266mm. Facing==velocity, camera front.
- Gates 32/32: HAIRGATE root offset 0.0mm, FLOORGATE sole +4.0mm both,
  SELFCOLL Kiriko min +3.7mm Adri +2.0mm, no pose lift.
- Exposure -0.52 -> -0.85 (washed bright reduced), 720x404 (v7 640x360),
  Cycles 8 samples adaptive 0.08 + temporal hqdn3d/nlmeans denoise,
  CRF17. Video 3.2s 10fps 32 frames sha256 61c4a9d2...

## Defects plain
- Grain remains (8 samples under shared-CPU load with parallel lanes;
  no OIDN headless). Texture detail is up, grain is the limiter now.
- Covered cars still read procedural-shaped; no uncovered real car pulled
  yet (Poly Haven has none; next pull is a CC0 uncovered vehicle).
- Background footprint buildings flat on the right; facade span partial.
- Still bright daylight; arms wing slightly at final idle; 10fps choppy.
- No traffic, no voice. XXXSL not landed (repo over quota).

Next ranked: 1) uncovered CC0 car + facade span full background;
2) higher-sample/OIDN render off-VM or when CPU free; 3) Pond/Megami/
Eirie idle+walk on this standard; 4) OpenVI export when archives exist;
5) voice layer.
