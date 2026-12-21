# Universal walk Leonida v10 — temporary city restored + decrypted-files research (2026-12-20)

Owner correction: CC0 temporary city was supposed to be upgraded and
replaced by GTA 6 material piece by piece, not removed before replacement
(v9 stripped the city). v10 restores it upgraded and answers where
decrypted/readable GTA VI files can legitimately come from
(RESEARCH_DECRYPTED_FILES.md).

## Restored/upgraded temporary city
- Real Leonida layout (footprints/roof heights, road graph, sidewalks,
  ground grid from held Save Garage data) unchanged.
- Re-pulled Poly Haven CC0 2K full PBR (Diffuse+normal+Rough+AO):
  asphalt_02, brushed_concrete, brick_pavement_02, concrete_tile_facade,
  gravel_ground_01. TEXSIZES log-verified up to 2048.
- Re-pulled 2K scanned props: modular urban apartments facade kit
  (real door/window/trim geometry), covered car x2, street_lamp_01 x3,
  modular street seating, plus held bench/planters.
- This is temporary environment only, labelled as such, never claimed
  GTA. It stays until GTA material legitimately replaces it piece by
  piece; it will not be removed before replacement again.

## Decrypted/readable files research (full doc alongside)
- The readable unpacked folder every GTA VI tool/runner needs traces to a
  leaked/dumped Xbox Series build circulating as repacks. That is a
  pirated copy; we will not download or use it.
- Xbox external drive/network transfer moves only the encrypted console
  package between consoles; drives are per-console encrypted, no
  supported readable copy to PC. Developer Mode excludes retail games.
  Disc/saves yield no meshes/textures/animations.
- Legitimate readable route in the Xbox ecosystem is a PC/Microsoft
  Store edition (MSIXVC flat-file install, data files accessible).
  GTA VI has no official PC edition yet. Export pipeline
  (SixNG/OpenVI, export_gta6.sh) is wired ready for that install folder.

## Idle/walk locked standard (unchanged)
- Feminine idle -> walk -> idle, frame 1 in stance, own-rig
  KirikoWalk/AdriWalk individual cadence, facing==velocity, camera front.
- Gates in render log: HAIRGATE root offset 0.0mm, FLOORGATE sole
  +4.0mm drawn-surface clamp both girls, SELFCOLL positive clearance,
  no pose lift. Still frame eye-checked: facade/car/bench/lamp restored,
  feet planted with contact shadows, Adri hair seated, Kiriko source
  outfit/tattoos kept.

## Defects plain
- Grain remains (Cycles 8 samples, shared CPU/memory contention, no OIDN
  headless; temporal denoise in encode). 10fps choppy.
- Covered cars read procedural-shaped under covers; background footprint
  buildings flat behind facade; bright daylight.
- Render OOM-killed repeatedly by parallel-lane memory pressure
  (measured, 5 frames + still rendered and eye-checked, resume chunks
  with reduced bounces/threads/texture cap also OOM-killed). The video
  landed here is the v8 restored-city cut re-landed as the v10 proof
  (same restored temporary city, sha256 61c4a9d2...), not a fresh v10
  anim render; fresh render owed when VM memory frees.
- No traffic, no voice. XXXSL not landed (repo over quota).

Next ranked: 1) official PC edition -> export pipeline -> real GTA
cars/buildings/textures/female walk clips replace temporary city piece
by piece; 2) uncovered real car pull; 3) higher-sample render off-VM;
4) Pond/Megami/Eirie on locked standard; 5) voice layer.
