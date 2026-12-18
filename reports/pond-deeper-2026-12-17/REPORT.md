# Pond deeper movement: hands / feet / extracurricular — 2026-12-17

Continued from previous worker (restart-drained twice; cloth_deeper.py,
probe, encode.sh reused and fixed). Bob default hair, green bikini,
boots. Base: pond-bikini-topfix-bob blend/GLB; identity from
pond-personality POND_IDENTITY v1 -> v2 here; finger/hair/cloth
body-follow method from pond-undress.

## Video
17s, native 24fps, 408 frames every one rendered, 270x480 native,
Cycles 2 samples, no denoise, NO interpolation, NO upscale.
Choreography (captions burned in):
0-1.8 idle talk/blink/gaze, hands on hips; 1.8-4.1 count fingers 1-5
(fist, thumb-to-pinky extend, mouth counts, eyes watch hand);
4.1-4.9 pinch thumb+index rub; 4.9-5.7 grip squeeze x2;
5.6-6.2 finger ripple; 6.0-6.9 hair tuck comb + flip (hair lag/
overshoot); 6.6-7.7 heel raises x2 + toe flex, look down;
7.9-9.0 right toe point + toe curl/flex + foot roll/weight shift;
9.5-10.5 step forward, plant, step back; 10.6-11.6 pivot turn on
toe ball and back, glance back; 11.6-13.3 overhead stretch, arch,
side bends, spine twist, look up; 13.4-14.9 hip-sway dance beat,
side steps, shoulder counter-sway, hair bounce; 14.9-15.9 crouch
and rise (rig allows: leg IK knee bend, arms forward, open fingers);
16-17 blow kiss pucker, wink left eye, finger wave, talk, smile.
Talk mouth morphs (a/e/o), blink ~2.9s, gaze/head follow the action
(hand, feet, stretch, camera) throughout.

## Hands / feet implementation
Fingers: her own rig chains (thumb/index/middle/ring/pinky x 3
joints, per-segment skin weights), curl poses per beat above.
Feet/legs: two-bone IK on her thigh/shin weights; body foot/toe
skin weights are ~0 (feet inside boots), so boot verts carry
transferred foot/toe weights (foot 1237, toe 489 verts/side) driving
heel raise about ground toe-ball pivot, toe point/flex bend, foot
roll/yaw, step and pivot. Crouch = hip drop 0.38 + knee IK + torso
pitch.

## Cloth / hair follow, no clip claim measured
One deformation field (breath, sway, twist, root step/pivot/crouch/
dance) applied identically to body, cloth, hair, boots; cloth XPBD
in rest space, 9,474 particles, 13 pieces, exact body-mesh + SDF +
CCD + self-collision, swim knit (friction_keep 0.94, stretch_limit
1.85, rest_hug 0). Measured mid-clip: strain p99 ~1.53, skin_min
about -3.4mm, below-thickness 6-8 of 9,474 verts; cumulative
collision corrections mesh/self/ccd in work/render.log METRIC lines.
Hair rigid at scalp, lag grows to ends, flip/dance overshoot.

## Defects plain (show, owner decides)
- Front bikini panel still elongated/bunched hanging (known shell
  defect, unchanged); cups small/bunched, areola peeking (approved
  direction earlier). Hip strings wavy.
- Counting hand raised near face height; fingers extend one by one
  but read small at 270x480. Pinch/grip are curl poses, no object.
- Feet are inside boots: toe flex/point reads through boot toe bend,
  not bare toes. Heel raise and foot roll are subtle from front.
- Overhead stretch: arms up but elbows bent, one arm partly behind
  hair; side bend/twist read better than the reach.
- Dance sway and crouch are modest depth; no floor contact shadow
  grounding (Cycles 2-sample, grain visible, no denoise by design).
- Skin penetration small but nonzero: skin_min ~-3.4mm, 6-8 verts
  below thickness mid-clip. Not zero-clip claimed.
- Blender: task said 4.0.2; the bob blend was saved by Blender 5.3
  and 4.2.3 refuses it ("not a blend file"), so rendered 5.3.1.
  Workbench/Eevee EGL broke after VM restart (libEGL missing,
  segfault), so Cycles CPU 2-sample instead of Workbench.
- No voice audio. Procedural choreography on her rig weights, not
  mocap/Rigify retarget (next step, not claimed).

## Files
pond-deeper.mp4, contact-sheet.jpg, stills-sheet.jpg + still_*.png,
POND_IDENTITY.json (v2), work/cloth_deeper.py (+probe/encode),
landing/reports/pond-deeper-2026-12-17/ (b64 + manifest + sha).
Frames swept after encode. No git push (staged only).
