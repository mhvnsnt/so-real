# Universal walk Leonida v14 — cars/buildings/ground textured upgrade (2026-12-22)

Owner Dec 22 02:04 CST: cars/buildings/ground still not textured/upgraded.
Parent steer Dec 22 03:50 CST: land eye-checked chunk proof now, do not
hold hours for full 60 under load/OOM retries; full cut owed, resumable.

## Landed full cut
- FULL 60-frame native HD cut (1280x720, 12fps, 5.0s,
  sha256 2dea7a2f07f4eaee9a4fbf46840b84da3106dd93e50be14552ba23447bb36394).
  First 13-frame chunk landed f7708b78 under parent steer; driver then
  finished 60/60, camera re-aimed facade-side (side -1.2) so traffic
  lanes enter frame, and the full cut was re-rendered clean 1-60.
  Eye-check f1/20/40/60: f20 carmine CarConcept full side driving past
  + graphite parked; f40 pearl far-lane car + parked; f60 pearl distant
  + parked; feet planted contact shadows, hair seated, no grain.
- No Steam/GTA material in scene: DepotDownloader owned depots not yet
  authenticated (parent lane), no readable Steam files held, nothing
  claimed GTA/Steam. Temporary lawful city, replaced piece by piece.

## Root causes fixed vs v13
1. v13 driver rendered TEXCAP=512, SAMPLES=1, ATHR=0.25, BOUNCES=1 —
   the wired 2K PBR was capped to 512px in the actual render, hence
   flat/pale. v14: full PBR sets (diffuse+normal+rough+AO) at 2K
   source, render cap 768-1024px under OOM pressure (named defect:
   not full 2K at render), SAMPLES=3 adaptive + OIDN denoise.
2. Traffic car invisible: two causes. (a) Lane/framing put it off-frame
   right. (b) pose_all hid ALL meshes (hide_viewport) for pose speed;
   depsgraph skips hidden objects, so moving-car matrix_world stayed
   stale at origin = invisible car despite correct CARGATE s/perp.
   Fixed: only girl meshes hidden; CARGATE now prints world bbox
   (correct ~4.6m span, z 2.3-3.7) every frame.
3. ToyCar retired. Real uncovered car: Khronos CarConcept sample,
   CC BY 4.0 (Eric Chadwick / Darmstadt Graphics Group), paint/glass/
   interior/tires PBR, scaled 4.6m. Graphite parked uncovered at curb
   s=-11 perp=5.2 visible textured in every frame; carmine near-lane +
   pearl far-lane linked duplicates driving both lanes with suspension
   bob, visible passes eye-checked f20 (carmine) and f40/f60 (pearl).
   Camera side +2.3 rotated view away from road (traffic 41deg off-axis,
   out of frame); side -1.2 facade-side fixes it, faces still readable.
4. Buildings: Poly Haven CC0 blue_plaster_weathered + brick_wall_006
   full 2K PBR sets pulled and wired (alternating footprint buildings,
   brick storefronts); modular urban apartments facade kit (real
   door/window/trim geometry) spans street wall s=-38.5..2.5 filling
   background; behind-camera spans/props dropped. Across-street span
   dropped: measured out of frame at this camera, RAM cost only.
5. Ground: asphalt/concrete tints darkened (0.30/0.33), UV tile
   4m->2.2m, grass 7m->4.5m, exposure -0.55; lane paint/curbs kept.
   Concrete/asphalt crack + texture detail visible eye-check.
6. Camera lens 42->34, dist 5.3, side 2.3 (front hemisphere, faces
   readable) so road + parked car enter frame right.

## Locked standard held (gates in work/anim.log)
- Shipped KirikoWalk/AdriWalk exact own-rig, individual cadence,
  feminine idle frame1 -> smootherstep blend -> walk -> blend -> idle.
- FLOORGATE sole_clear_mm 4.0 every rendered frame (drawn surface).
- HAIRGATE root_offset_err_mm 0.0 (Adri hair source-exact).
- SELFCOLL-GATE 60 frames both, min_clear_mm 2.1, no pose lift.
- GAITMEASURE kiriko cadence 111spm foot_swing 771mm; adri 103spm
  foot_swing 571mm (individual cadence held).
- Facing == velocity (dot=1.0), camera front hemisphere asserted.
- Kiriko source outfit/tattoos, native 1280x720, OIDN, no grain
  eye-check f1/f7/f13: feet planted + contact shadows, hair seated.

## Defects plain
- Render texture cap 768px (OOM), below 2K source; across-street
  footprint buildings read flat pastel at distance (plaster/brick PBR
  wired, facade-kit windows on street-wall side); left horizon pale
  sky strip; no trees; 12fps; no voice.
- Temporary CC0/CC-BY city, never claimed GTA/Steam.
