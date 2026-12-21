# Universal walk Leonida v13 — ground / cars / buildings upgrade (2026-12-21)

Owner: upgrade ground, cars, buildings from Steam/Xbox game code and
modding-community material; environment, lighting, physics; native HD
video, landed, defects plain.

## Source state, plain
- Verified Xbox/Steam inventory carried (GTA VI Ultimate Xbox, WWE 2K26,
  UFC 6, Game Pass to 2027-01-12; Steam vil3m TEKKEN 7 / WWE 2K19/20/22 /
  Wrestling Empire / Fire Pro / Gang Beasts / Brawlhalla, no GTA Steam).
- Steam owned-depot pull (DepotDownloader + WrestleMINUS/repak/FModel)
  is wired but still needs owner Steam QR login; no readable Steam game
  files held yet. GTA VI readable own-copy folder still not held; saves
  hold layout/catalogue/schema only. No pirated/leaked archives pulled.
- So v13 upgrades with lawful free modding-community material, labelled
  temporary, replaced piece by piece when GTA/Steam own-copy exports
  land. Temporary city never removed first, never claimed GTA.

## Ground upgrade
- Root cause found: v12 ground/building textures were diffuse-only in
  the scene assets folder, so tex_mat fell back to bump-from-diffuse.
  v13 pulled full Poly Haven CC0 2K PBR sets (Diffuse + nor_gl + Rough
  + AO) for asphalt_02, brushed_concrete, concrete_tile_facade,
  brick_pavement_02, gravel, leafy_grass; normal/roughness/AO now wired.
- Grass ground: was 1K diffuse with EXTEND clamp sampled over a tiny
  land-UV range (flat colour). Now leafy_grass 2K full PBR, 7m tile
  repeat, real grass detail.
- Real Leonida layout kept: road graph, sidewalks, curbs, lane paint,
  building footprints/roof heights, ground grid contact.

## Cars upgrade
- Covered scanned cars kept parked (Poly Haven CC0).
- New uncovered moving traffic: Khronos glTF sample ToyCar (PBR,
  modding-community sample, scaled to real 4.4m) and CesiumMilkTruck
  driving lane with suspension bob physics. Milk truck dropped:
  render OOM measured exit 137 with both new facades + truck.
- AI-generated CC0 sedan (Mint) rejected: soft panels, AI model.
- Road barriers, street_lamp_02 x2 added (Poly Haven CC0).

## Buildings upgrade
- Second modular urban apartments facade span added (flat-horizon fix),
  Poly Haven CC0 real door/window/trim geometry. Factory facade pulled
  but dropped: render OOM measured with both facades.
- Background footprint buildings now full-PBR facade/storefront/roof.
- Island trees pulled but dropped: 40MB scanned bin OOM-killed the
  render (measured exit 137); named defect, palms/trees still owed.

## Lighting / physics / locked standards
- Sun 3.6->4.1, sky 0.50->0.62, exposure -0.55->-0.42 (richer grade).
- Locked: shipped KirikoWalk/AdriWalk exact own-rig individual cadence,
  idle-pose quintic crossfade, frame 1 in stance, HAIRGATE 0.0mm,
  FLOORGATE sole +4.0mm drawn-surface, self-collision positive no pose
  lift, facing==velocity, camera front. Gates in anim.log.

## Defects plain
- Temporary CC0/Khronos city, never claimed GTA; ToyCar reads toy-like
  up close, milk truck low-poly; covered cars still procedural-shaped;
  no trees (OOM above); 12fps; no voice; grain/OIDN as v12.
- Landed video is a 30-frame native HD chunk (2.5s, 1280x720, 12fps,
  sha256 e10266df...), NOT the full 60-frame cut. Frames 31-60 owed,
  resumable work/render_driver.sh (frame 31 already rendered).
  Render OOM-killed repeatedly (exit 137) with trees/factory/truck and
  at frame 4 before trimming seating/fence/third covered car and
  capping prop textures 512; those trims are named above.
- Traffic ToyCar is NOT visible in frames 1-30 eye-check (lane/offset
  defect, car passes off-frame or under surface); uncovered traffic
  visible pass still owed. Covered cars are the visible cars.
