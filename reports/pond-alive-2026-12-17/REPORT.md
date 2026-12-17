# Pond alive — back-strap glitch fix + talking/moving/clothing interaction — 2026-12-17

Owner verdict on v5: back strap pull glitched — skin-colored widening,
looked like pulling skin instead of strap. Then: animate her alive —
talking facial morphs/mouth, moving, grabbing own bra straps pull/snap,
panties down/up reveal anatomy, clothing interaction with collision.

## Back-strap glitch root cause + fix
- v5 grab patch radius 0.11 covered the whole back-strip width and
  dragged under-strip stitches; strip widened and skin showed through.
- Render subdivision on the 245-vert back strip smeared it wider.
- Fix: narrow fingertip grab radius 0.042 on strap centre only,
  pull 0.30 (was 0.42), no render subdivision on back strip.
- Result eye-checked back view: strap stays narrow green, strap only,
  hand behind pulls it out, snaps back. No skin widening.
- Metric t=16.0 back strip disp mean 0.127/max 0.241, skin med 51mm
  (pulled clear of skin), strain p99 1.41.

## Alive layer wired
- Her own face morphs (67 keys captured): mouth-a/e/o talking cycle,
  mouth-smile, brows-upper, Blink every 3.4s, eyes-look.
- Two-bone IK arms (law-of-cosines elbow, pole hints) driving proper
  linear-blend skinning from her own rig weights (upper_arm/forearm/
  hand+finger groups). Forearm/hand weights normalized — no T-pose
  streak blend.
- Hand targets choreographed to cloth grab patches: bra cups+halter
  straps pull down-out snap (5.2-8.6s), panties hip straps+panel down
  hold up (9.6-13.2s, anatomy revealed above panel), back strap out
  snap (14.8-17.6s), talking gestures + wave (0-5s, 18.8-22s).
- Breathing chest, body sway (cloth+hair+boots same sway), breast/butt
  jiggle oscillators on snap beats.
- Cloth: v5 solver retained — XPBD anisotropic swim knit, strain
  limiting 1.35, seam tear points, exact body-mesh + SDF + CCD +
  self-collision (1.91M mesh / 97.6k self / 77.8k CCD corrections).
- Bob default hair throughout.
- Top animation stack registered: Rigify control rig + IK/FK,
  shape-key facial rig + jaw bone, viseme lip-sync, Mixamo/ActorCore
  retarget onto Rigify, corrective shape keys. This clip uses her
  shipped morphs + IK skinning directly; full Rigify/mocap retarget
  is next step, not claimed done.

## Video
pond-alive.mp4 — 21.3s, 540x960, captions per beat.
sha256 cb1541476a85cacb1ee6f5bd717bb086fb7eef020ccf0798b620f437fb288c27
Eye-checked contact sheet every beat.

## Defects plain (show, owner decides)
- Cups blobby/pointed, areola peeking uneven (existing shell defect).
- Front panel elongates and bunches into knot after panties down/up;
  does not fully snap to rest shape.
- Back strap bunches after snap-back.
- Hands reach near straps/cups, grip contact not exact finger wrap.
- Hair back reads as solid block from behind.
- No voice audio (no TTS on machine); mouth cycle + captions only.
- Torso/legs mostly static sway; no walk cycle in this clip.
- Low-res render upscaled, motion interpolated (shared CPU).
