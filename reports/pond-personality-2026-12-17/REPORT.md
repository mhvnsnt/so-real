# Pond personality v1 + string tension + blur fix — 2026-12-17

Owner verdict on pond-alive: bikini/strings stick to body — pulling the
front should stretch the strings, tension must propagate, full collision
on strings and pieces. Motion looked interpolated/blurred. Save
animations/keys/morphs in repo main. Animate her feminine/sexy: stand,
look around, blink, hands on hips, individual identity/movement/face.

## Why strings stuck (measured, not guessed)
- Broad garment anchors (hip-string fronts, panel corners/side seams, cup
  apex/outer, bands) were pulled to rest at 0.50 per substep × 16
  substeps/frame = effectively hard-pinned to the body.
- Tangential friction keep 0.85/substep damped sliding; contact adhesion
  zone +6mm; strap pretension 0.84 hug.
- Fix: slack long-range tethers (LRA standard), anisotropic — strong
  against gravity sag, weak outward — with per-piece release under hand
  pull (tether scale 0.12 on pulled pieces), so tension propagates
  panel → stitches → hip strings elongate/slide → knots. Friction keep
  0.90, adhesion zone +2mm, shell pretension 1.00 / strap 0.90, shell
  strain limit 1.75 (swim knit), strap strain limit 1.35, strap
  stiffness 0.98, shell compress 0.78 / bend 0.68.
- Full collision retained on every piece/string: exact body-mesh +
  SDF + CCD + cloth self-collision, 9,474 particles, 13 pieces.
- Measured panel pull, final render (t=3.17 idle → t=5.83 pull): panel
  disp mean 0.087→0.145, panel skin med 28→81mm, hip-string strain
  mean 1.27→1.41, p90 1.73→2.06, hip strap disp 0.046→0.092.
  Collision corrections final: mesh 439,855 / self 79,474 / CCD 15,138.
  Strings stretch and slide; they do not stick.

## Why it blurred (cause + fix)
Previous clip: only 2.5 real frames/sec rendered, ffmpeg
`minterpolate` invented frames to 15fps, `hqdn3d` denoise smeared,
270×480 upscaled to 540×960, 1-sample Cycles. That is the blur/ghosting.
Now: native 12fps, every frame really rendered, 288×512 native, Eevee TAA1 shadows off, NO interpolation, NO denoise filter, NO upscale.
(Eevee software GL works here; Cycles measured 36s/frame at 12 samples
under shared-CPU load.)

## Personality / identity
POND_IDENTITY.json: home pose hands-on-hips weight-shifted sexy idle,
slow hip sway + shoulder counter-sway + spine twist, breathing, gaze
sweep left/right, look down at her own clothing when she pulls it, back
to camera smile/grin, blink ~3.1s, brows-cheerful/upper, mouth-smile.
All 67 shipped morph keys catalogued; 9 driven this clip. Choreography:
0–3.8 idle look/blink, 3.8–7.2 right hand pulls front panel (strings
stretch), snap 7.2, 7.6–10.4 idle, 10.4–13.0 left hand pulls hip string
out, snap 13.0, 13–15 final hands-on-hips pose. Bob default hair.
Arm IK from her own rig weights; full Rigify/mocap retarget next, not
claimed done.

## Defects plain (show, owner decides)
- Front panel still bunches/elongates at rest (known shell defect),
  cups sparse/small with areola peeking (approved design direction).
- Hands reach near panel/string, finger grip not exact wrap.
- Hair back solid; torso/leg movement is sway/weight-shift, no walk.
- 288×512 native is small; chosen so every frame is real under shared
  CPU load instead of interpolated upscale.
- No voice audio in this clip.
