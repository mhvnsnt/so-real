# Universal Walk Leonida v21 - relaxed feminine idle arms

Date: 2026-12-23. Owner question 18:27 CST: first second and last second,
what is that default standing pose, arms stiff (Adri arms out front,
Kiriko arms stiff weird)?

## Plain answer: what that pose was
Not their source pose and not a shipped idle clip. It was our authored
idle base in pose_girl(), the pose the walk clip crossfades from/to
(idle 0-0.9s, blend-in 0.9-1.8s, walk, blend-out 3.1-4.0s, idle 4.0-5.0s):
- Adri: hands clasped in front at targets (+-0.09, -0.40, ~1.03), 40cm in
  front of her belly, held exact by two-bone IK with shoulder-height
  elbow poles. That is the arms-stuck-out-front look.
- Kiriko: left hand fixed on hip target, right hand hair-touch target
  (-0.30,-0.10,1.50) in first/last second, same fixed-target IK.
- Worst part, measured in v21 eye-check: the self-collision solver then
  pushed BOTH upper arms outward up to 0.55 rad whenever either hand
  rested near hip/belly, because its clearance margin was 45mm on
  bone-centre points. Resting contact read as penetration, so arms got
  shoved out into the stiff diagonal A-pose shape.
- No clavicle drop, no wrist/finger softness, targets static except hip
  sway offset. Fixed targets + locked elbows = stiff.

## Fix (IDLE_RELAX=0 reproduces v20 idle for A/B)
- Adri: loose low clasp close to body (hands +-0.14, -0.24, ~0.98,
  asymmetric heights), elbows dropped.
- Kiriko: left hand rests low on hip surface, right arm hangs relaxed,
  hand soft at front thigh. Hair-touch removed from first/last second.
- Elbow poles lowered (z 1.16 -> 0.88, back 0.34): elbows hang below
  shoulder line, upper arms hang close to body.
- Clavicles drop/roll with breathing, wrists soft-lagged, finger curl
  base halved, hand targets carry breathing/sway-lag micro-motion.
- Self-collision: per-side measure/push (only offending arm moves),
  margin 45mm -> 28mm (bone-centre to skin contact), idle push cap
  0.16 rad (walk keeps full clearance cap). Approx ellipsoid/capsule
  collider still reads resting contact negative (-45mm Kiriko); visual
  eye-check is the penetration gate, named plainly.
- Walk untouched: shipped KirikoWalk/AdriWalk default drafts, feminine
  arm layer, foot IK, v11 crossfade all as v20.
- Render: libEGL missing on VM now, GPU compositor aborted every render;
  compositor + denoise device forced CPU in scene.py. OIDN denoise off
  (CPU too slow), ffmpeg hqdn3d in finish, grain named as defect.

## Cut
universal-walk-leonida-v21-idleproof24.mp4 - IDLE PROOF, 24 frames
(f1-12 first idle/blend-in start + f49-60 blend-out/last idle), native
1280x720, 12fps, 2.0s, sha256 1b30c32e...aff2. NOT full 60f cut: middle
walk frames 13-48 owed, resumable work/render_driver.sh (frames kept).
Render ~55s/frame under parallel load forced segment proof first.
Eye-checked f1/f10/f54/f60 contact sheet: arms hang relaxed both girls
first and last second, Adri hands low close (slight out angle at f60
closer camera, no longer stuck out front), Kiriko left hand at hip,
right arm relaxed, hair seated, feet planted, FLOORGATE sole +4.0mm,
HAIRGATE 0.0mm.

## Defects plain
Grain (SAMPLES=1, no OIDN, ffmpeg denoise only); texture caps city
256/girls 512; temporary CC0/CC-BY city never claimed GTA/Steam; 12fps;
no voice; approx self-collision collider reads resting contact negative
(above); Adri clasp reads more hands-at-thighs than clasped at this
camera distance.

## Ranked next
1. Owner verdict on relaxed idle; tune clasp/hip-hand per girl.
2. Finish any owed frames to full 60f cut, re-land.
3. Pond/Megami/Eirie same relaxed idle fitted per body.
4. Steam approve tap / GTA own-copy replacement when readable.
