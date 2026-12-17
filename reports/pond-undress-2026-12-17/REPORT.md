# Pond undress/redress + fingers + hair/cloth body-follow — 2026-12-17

Owner verdict driving this: fingers/hands stiff, needs human movement,
life/AI logic, jiggle, breathing; clothes and hair must sense/follow the
body with no phasing/clipping; cloth too tight/stuck, must stretch away;
study real undressing motion; untie top, slip bottoms off, redress,
realistic; top industry animation/cloth systems wired in; watch at 60Hz.

## What was built (16s, native 60fps, every frame rendered, 270x480)
Choreography from real undressing sequence: idle talk (mouth morphs,
gaze, blink, finger flex) -> both hands behind neck, pinch/wiggle knot
(finger pinch pose) -> pull cups out (stretch away) then down to waist,
breasts revealed, jiggle impulse -> thumbs hook hip strings, slip
bottoms down thighs, anatomy revealed -> hold, look down, smile ->
pull bottoms back up, snap jiggle -> lift cups back -> retie behind
neck -> final pose, talk, finger wave. Bob default hair throughout.

## Fingers/hands (was stiff)
Her own rig finger chains (thumb/index/middle/ring/pinky x 3 joints,
per-segment skin weights from the blend) now articulate every frame:
idle flex wave per finger, pinch (thumb+index) for knot work, hook/grip
curl for pulling fabric, open finger wave final. Joint angles inside
human ranges (knuckle <=~55deg, middle <=~65, tip <=~45 at full grip).
Stills v1 eye-check caught finger triangles stretching to T-pose
(identity blend); fixed by basing finger verts on the hand transform.

## Hair + cloth follow body, no phase/clip
Root cause of phasing: body animated (sway/twist/breath/head) while
cloth/hair only got a translation offset, so skin moved through fabric
and hair detached from head. Fix: ONE deformation field (breathing,
hip sway, shoulder counter-sway, spine twist, head yaw/pitch) applied
identically to body, every cloth piece, hair and boots. Hair is rigid
at the scalp with lag/overshoot growing toward the ends (secondary
motion); cloth near breast/butt rides the same jiggle oscillators as
skin. Cloth physics/collision still run in rest space (exact body-mesh
+ SDF + CCD + self-collision, thickness offset, swim-knit strain limit
1.85, seam tear points), so relative cloth/skin registration cannot
drift from animation mismatch.

## Cloth stretch away / undress mechanics
Anchor tethers release per garment state (untie: top anchors -> 0.05,
underband 0.30 keeps top bunched at waist; slip: bottom anchors ->
0.05; redress restores seating). Friction keep 0.94 (slides, not
stuck), strap pretension 0.95. Grab patches at cups/halter/hip
strings/panel/back strip follow hand choreography; tension propagates
through stitches/strings.
Measured (stills run): t=8.8 bottoms down panel disp mean 0.236,
hip-string strain mean 2.15/1.93 (strings stretch, not stick);
collision corrections by t=15: mesh 583,609 / self 153,899 / CCD
45,491. Skin penetration: below-thickness verts 2-10 of 9,474 at
sampled times, skin_min about -0.5 to -3.6mm (small, named below).

## Life / behaviour logic
State-driven, not sentience claimed: attend (gaze/head look at knot,
cups, bottoms while working), react (smile/grin/brows on reveal and
snap), talk to camera idle/final (mouth-a/e/o morph cycle), blink
~2.9s, gaze sweep, breathing, weight-shift sway, breast/butt jiggle
oscillators with impulses on cup drop, bottoms down/up snap, redress.

## Standards wired / referenced
XPBD/PBD cloth with strain limiting, thickness/skin offset and
friction (Marvelous Designer collision-thickness practice; XPBD
compliance/substeps literature), secondary motion lag/overshoot/
settle for hair and soft tissue, finger grip/pinch pose ranges,
two-bone IK arms with pole hints, shape-key facial rig. Full
Rigify/mocap retarget and runtime Godot cloth remain next, not
claimed done. No closed-source/decrypted game animation was pulled
into this clip; motion is choreographed on her own rig/morphs.

## Defects plain (eye-checked stills + contact sheet)
- Hands reach near fabric, finger grip is not exact wrap on straps;
  knot pinch happens behind neck, mostly hidden from camera.
- Cups bunch into blobs at waist; halter string still loops thinly
  around neck while top is down.
- Front panel elongates/hangs between thighs when bottoms are down
  (known panel shell defect); anatomy reveals above it.
- Small skin penetration remains at sampled times (2-10 verts below
  thickness, min about -3.6mm); not zero-clip claimed.
- 270x480 native, Workbench texture shading chosen so all 960 frames
  are real at 60fps under shared-CPU load (Eevee measured ~7s/frame
  here); skin reads darker than Eevee stills. No interpolation/
  upscale/denoise.
- No voice audio; mouth cycle + captions only. Legs sway only, no
  step-out of bottoms (slip to thighs and back up).
