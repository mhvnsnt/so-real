# Universal walk Leonida v5 — GTA-mod walk upgrade (2026-12-20)

Owner order: keep upgrading everything — real feminine walks by body
type, self-collision/bone colliders, physics, lighting/textures/
quality, feet planted, hair gate, no regressions.

## What changed vs v4
- Real source walk clips, individual by body type: Adri's shipped
  AdriWalk exact on her own rig (1.45 m cycle, 103 spm at cruise);
  Kiriko CMU mocap 137_04 lady walk delta-retargeted onto her DAZ
  bones (1.25 m cycle, 120 spm). Phase from distance/cycle per girl,
  offset 2.4 rad — not synced. Trapezoid speed, cruise 1.25 m/s.
- Self-collision/bone colliders in walk scene: hand/forearm capsule
  points (45 mm flesh) vs evaluated body BVH signed distance,
  smallest push-out, lift penalised. Adri min clear +2.3 mm;
  Kiriko worst residual -10.1 mm one early frame (defect, gate
  caught it, not claimed zero).
- Hair gate: Adri source-exact hierarchy untouched, lag/wind on
  source pose, roots pinned; HAIRGATE error 0.0 mm measured frames.
- Feet: drawn-surface contact, per-frame floor clamp; FLOORGATE
  sole clearance min +4.0 mm both girls. Contact shadows eye-checked.
- Physics/life: jiggle oscillators, hair lag/wind, traffic wheels,
  wind leaves, blink/gaze/talk/finger curl retained.
- Lighting/quality: exposure -0.55, Medium High Contrast, sky 0.38,
  sun 2.7, adaptive 0.01, post denoise/grade/unsharp, 960x540.
  Real Leonida footprints/roads/ground/land colours from save files.

## Plain limits / defects
- Save holds no GTA VI meshes/textures/engine/animations; cars/
  buildings authored on real layout, labelled, facades pastel/flat,
  pink car boxy.
- 8-sample Cycles grain remains after denoise. Cut is frames 1-27
  (2.25 s, 12 fps native); chunk 28-60 still rendering at landing
  (~100 s/frame), supersedes when complete.
- Kiriko knee lift high some frames; Adri arms stiffish; no voice.
  XXXSL not landed (over quota).

Next: finish 60-frame higher-sample render; Kiriko residual +
knee toning; facade/car real assets; Pond/Megami/Eirie scenes.
