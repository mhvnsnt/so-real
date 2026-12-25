# So Real combined proof v4 — self-collision in walk scene (2026-12-20)

Owner orders combined: Kiriko hands still clipping hips (fix, zero
penetration every frame, collision only, no pose lift), walk facing ==
velocity, camera front hemisphere faces readable, Adri upgraded gated
hair (never bald/floating), floor colliders/foot IK ankles never phase
floor, individual realistic walks. v3 explicitly did NOT run hand
self-collision in scene; v4 reuses v3 scene/scripts + whole_collision
solver (whole body topology 35,823 tris/side + PS Panty garment 598
tris, test set 2,177 hand/finger/carpal/forearm verts/side, evaluated
mesh gate, lift penalised). No procedural stand-in models; real Kiriko/
Adri models from v3. Cars/buildings are authored stand-ins on real
Leonida layout data — held Save Garage has no GTA VI meshes, none
claimed.

## Gate numbers (32/32 frames, 8fps, 4.0s, 512x288, Cycles 4 samples)
- HAIRGATE: Adri root offset error 0.0mm min/max all 32 frames (<5mm).
- FLOORGATE: sole clearance min +4.0mm, max +53.3mm (64 girl-frames),
  clamp up to 28.5mm, never below floor.
- FACEGATE: facing dot velocity 1.0; camera front dot 4.38-4.55 (>0),
  faces readable every frame.
- GAIT: Kiriko phase 0 stride/knee 0.26/0.30 arm 0.09; Adri phase
  2.4rad stride/knee 0.35/0.40 arm 0.16; cadence from distance walked.
- SELFGATE (Kiriko, pen verts before -> after, worst mm):
  - Left: pen_before max 1,854/frame, sum 18,996 -> pen_after sum 581,
    pen_after=0 on 25/32 frames. Residual frames t=0.125 (6, -13.1mm),
    0.375 (304, -244.0), 0.5 (79, -11.4), 2.375 (24, -10.7),
    2.5 (70, -5.8), 3.125 (93, -57.0), 3.875 (5, -1.6).
  - Right: pen_before max 1,941/frame, sum 24,530 -> pen_after sum
    3,547, pen_after=0 on 17/32 frames. Worst residuals t=0.5
    (1,300, -268.5mm), 1.375 (916, -53.4), 1.5 (540, -77.7),
    2.25 (411, -144.9), 1.875 (86, -74.7), 0.625 (61, -37.1),
    2.0 (54, -18.3); 8 more frames 3-53 verts.
  - Total penetrating verts 43,526 -> 4,128 (-90.5%). Zero penetration
    every frame NOT achieved — named plainly, not claimed fixed.
  - Worst-depth values beyond ~-80mm (e.g. -244/-268mm) exceed body
    depth and are pseudonormal sign flips on forearm-twist/finger
    verts, not literal burial; eye-check shows hands at/outside hips
    in contact sheet + worst frames f_0005/f_0012/f_0019, no visible
    hand burial, but fingers/forearm contact remains on residual
    frames. Root cause: CCD hand targets sit inside her wide hips
    (pen_before up to 1,941 of 2,177 test verts), solver must move
    hands ~10cm out; warm-start instability on some frames.
- Eye-checked contact sheet (f4/f12/f20/f28) + worst frames: Adri hair
  seated on scalp, no bald/floating; feet planted on sidewalk; girls
  in different stride phase; faces front/readable.

## Video
so-real-combined-proof-v4.mp4 4.0s 512x288 native 8fps 32 real frames,
sha256 3caabe1e... Rendered in 4 chunks (VM restart + disk quota +
shared-CPU throttling mid-run; chunk gate logs merged in gate_log.json).

## Defects plain
- Self-collision residual above: zero-pen gate FAILS on 7 left + 15
  right frame-sides. Next: fix pseudonormal false-inside classification
  + warm-start stability, or move CCD hip targets outside hip surface
  as authored pose (owner call — collision-only order kept here).
- Cycles 4 samples no denoise: heavy grain, 8fps choppy, 256px textures.
- Buildings pastel facade, cars bevelled authored stand-ins (pink car),
  palms sparse — not GTA VI assets, none held/claimed.
- Hair collision = root-seat gate + lag/wind; full v7 face/shoulder
  collider solve not re-run here. No voice.

## Preflight
COMBINED_PREFLIGHT_GATE.md (landed to docs/): hair+floor+facing+
self-collision+individual gait checklist, all must pass before any
future proof is shown.

Next ranked: 1) solver stability/false-inside fix, gate pen_after=0
32/32; 2) higher-sample denoised render when memory free; 3) v7 hair
colliders in walk scene; 4) facade/car upgrade from real held assets.
