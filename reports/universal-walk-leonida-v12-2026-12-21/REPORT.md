# Universal walk Leonida v12 — native HD chunk (2026-12-21)

Owner: keep improving HD native, blending, environment, physics from
verified Xbox/Steam inventory + modding pulls; video land.

## Improvements in scene (work/scene.py)
- Native 1280x720 render (v11 was 640x360 upscaled to 720p), Cycles
  OIDN denoise, temporal hqdn3d encode, CRF17. Frame 1/4 eye-checked:
  grain gone, feet planted contact shadows, Adri hair seated,
  Kiriko source outfit/tattoos kept, feminine idle stance frame 1.
- Finger blending: quaternion hemisphere shortest-path before clip
  slerp (q/-q sign flip spun Kiriko rPinky1 173.6deg in v11) plus
  finger/thumb joint delta cap 28deg/frame.
- Environment fuller: re-pulled Poly Haven CC0 2K covered car, street
  lamps, modular street seating, facade kit (API include list);
  held bench/planters; added chainlink fence, extra bench/planter,
  third covered car. Temporary city labelled temporary, never claimed
  GTA, replaced piece by piece on GTA export. Richer grade exposure
  -0.55, sky 0.50 (v11 washed pale).
- Verified inventory wiring: XBOX_STEAM_INVENTORY_WIRING.md (Xbox GTA
  VI Ultimate/WWE 2K26/UFC 6/Game Pass to 2027-01-12; Steam vil3m 90
  licenses TEKKEN 7/WWE 2K19-22/etc, no GTA Steam, physical counts).
  Slots for SixNG/OpenVI GTA export, DepotDownloader owned Steam
  depots, Tekken 7 Cape/Western Heart. No pirated archives.

## Gates (frames rendered)
FLOORGATE sole +4.0mm both girls every posed frame; HAIRGATE 0.0mm;
SELFCOLL positive (min +2.2mm in tail log), no pose lift;
facing==velocity, camera front. Locked shipped KirikoWalk/AdriWalk
exact own-rig, idle-pose quintic crossfade unchanged.

## Defects plain
- Landed video is an 8-frame native HD chunk (0.67s, 1280x720,
  12fps, sha256 156f64a5...), NOT the full 60-frame cut. Full render
  resumable via work/render_driver.sh (frames 9-60 owed): VM load
  40-63 from parallel lanes, frame time 2-12 min, service restart
  killed one run. Eevee headless Vulkan unavailable (measured).
- Background right still flat horizon, covered cars read
  procedural-shaped, fence placed at z0 far background, no
  traffic/voice, 12fps. GTA meshes/textures/animations still await
  readable own-copy export; temporary city stays until replaced.

Next ranked: 1) finish frames 9-60 native HD when load clears,
encode full 5s; 2) GTA/Steam owned-depot exports into slots;
3) Pond/Megami/Eirie on locked blend standard; 4) voice layer.
