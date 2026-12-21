# Universal walk Leonida v7 — feminine idles/stances, PBR, anti-grain (2026-12-20)

Owner verdict on v6: walk locked standard, better. Needs better idles,
feminine stances/movements, less grain, textures/cars less flat/procedural,
pull GTA/OpenVI modding material, upgrade physics/environment/lighting/
animations.

## Feminine idles + stances (new idle layer, blends into locked walk)
- Timeline now idle -> walk -> idle (3.2s, 32 real frames @10fps native,
  no interpolation): stance readable before/after the locked v6 walks
  (KirikoWalk/AdriWalk exact own-rig, individual cadence 111 vs 103 spm,
  foot swing 748 vs 576mm, step width 192 vs 266mm — measured).
- Kiriko sultry contrapposto: weight on left leg, right knee soft, foot
  turned out, hip cocked, hand-on-hip + hair-touch gesture, slow sway,
  head tilt, blink/wink/gaze, finger curl, breathing, jiggle oscillator.
- Adri bright stance: knees soft, feet turned out, right toe-tap to beat,
  hands clasped front in idle, bouncier sway/bounce, double-blink, gaze,
  finger curl. Idle offsets scale by (1-walk_env) so walk is untouched.

## Grain / textures / lighting / environment
- Grain root cause: Cycles 8 samples v6. v7: 20 samples adaptive
  (threshold 0.025), indirect clamp 2.5, glossy blur, caustics off,
  persistent data, ffmpeg nlmeans+hqdn3d temporal denoise, lanczos to
  640x360. Grain reduced, not gone (OIDN absent in headless build;
  shared-CPU 1.5 cores caps samples — named defect).
- Full PBR now: sibling normal (_nor_gl) + roughness (_Rough) maps wired
  for asphalt/concrete/paving/gravel/grass/facade (v6 diffuse+bump only).
  Building facade UV 12m tile -> 3.5m tile (detail at real scale).
- Lighting: sun 2.7->3.6, sky 0.38->0.62, AgX exposure -0.52, real shadows.
- Env: real Leonida layout (footprints/roof heights/road graph/ground
  grid from held Save Garage data), Poly Haven CC0 modular facade kit
  (real door/window/trim geometry), covered car x2, bench/planters.

## GTA / OpenVI pull — plain audit
- OpenVI already pulled + built Dec 20 (~/workspace/openvi-pull-dec20,
  openvi-build-dec20-report.md): archive audit = 0 readable GTA VI
  RPF9/.xvd/.xvc archives on this machine. OpenVI exports vehicles/
  characters/animations/map/textures only from your own-copy game files;
  Save Garage holds layout/catalogue/schema only, no meshes/textures/
  animations/engine. So no GTA car/building/texture/animation was wired
  and none is claimed. Route ready the moment readable own-copy install
  files exist: list_archive/export -> wire local-only.
- Covered car is a real scanned CC0 model but reads procedural-shaped
  under its cover — named defect; a real uncovered CC0 car is next pull.

## Physics / gates (32/32 frames)
- HAIRGATE Adri root offset error 0.0mm every frame (source-exact seat,
  lag/wind on source chain pose, roots pinned).
- FLOORGATE sole clearance +4.0mm both girls every frame, drawn-mesh
  BVH raycast clamp, feet planted, contact shadows eye-checked.
- SELFCOLL physics-asset colliders: Kiriko min clear +3.7mm, Adri
  +2.0mm, no pose lift, hands slide clear of hips/thighs.
- Facing==velocity, camera front hemisphere asserted; heads in frame
  (first v7 attempt cropped heads — caught on contact sheet, camera
  pulled back, full re-render).
- Video 3.2s 640x360 10fps, sha256 ec741e52...

## Defects plain
- Grain reduced not eliminated; 10fps choppy; washed bright daylight.
- Background footprint buildings still flat boxes behind hero facade;
  covered cars read procedural; no moving traffic; no voice.
- Adri clasp reads subtle at this size; Kiriko arm wing from collision
  push on some walk frames; shoulder-yaw metric wraps (358deg artifact,
  named, not claimed).
- VM restart mid-lane removed Blender; reinstalled 4.0.2 and re-rendered.
- XXXSL not landed (repo over quota).

Next ranked: 1) uncovered real CC0 car + facade span full background;
2) higher-sample/OIDN render off-VM; 3) Pond/Megami/Eirie idle+walk
scenes on this standard; 4) OpenVI export when own-copy archives exist;
5) voice/prosody layer.
