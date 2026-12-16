# Pond bikini cloth physics v2 — owner verdict fix — 2026-12-16

Owner verdict on v1: clothing hardened shell, not moving/deforming/coming
away from skin; neck strings floating not flush; under straps wrong.

## Root causes found and fixed
1. **Shape keys overrode render**: cups, front panel, back strip and body
   carry 67 shape keys. Writing simulated positions to mesh vertices does
   not change the evaluated/render mesh while shape keys exist — those
   pieces literally never moved on screen in v1 (verified by test:
   vertex write +0.5, evaluated mean unchanged). Fix: clear shape keys on
   render copies (all values 0 except Basis, authored shape preserved).
   Body jiggle/squish also only became visible after this fix.
2. **Rest tether hardened cloth**: v1 pulled every vertex to its rest
   shell 1–3% × 72 applications/frame (~77%/frame). Removed. Holding now
   comes from skin-contact friction + elastic hug only where cloth touches
   skin; peeled cloth is free to deform.
3. **Floating strings**: straps authored 13–17mm off skin and pinned there.
   Every piece now seated flush on skin before sim (smoothed normal shift,
   median skin distance 4–6mm), halter rerouted behind neck (authored path
   hooked forward at neck front), pins only at knot/side tension points.
4. **Whole-piece rigid drag**: grabs were whole cups/panel half. Now
   localized gaussian grab patches; rest of piece follows through cloth
   constraints — peel, stretch, wrinkle, snap back.
5. **Solver**: Jacobi PBD exploded on snap-back. Replaced with
   graph-colored Gauss-Seidel PBD (19,502 constraints, 38 colors),
   per-group stitch stiffness (cups slide on underband string, hip straps
   hold while panel peels), body SDF collision 3.5mm clearance.

## Video
`pond-cloth-physics-v2.mp4` — 19.4s, 540x960, 15fps, captions per beat.
sha256 90d9e3bd7a350857964857bdce2123922a6d56840efc64fa27c91ba6c0b18e48
Contact sheet eye-checked at every beat peak. Bob default hair.

Beats: panel grab pull side/out peel stretch snap back; cups pull down
peel, halter/side/underband straps stretch connected, underband stays
flush under bust, snap up + breast jiggle; cups pull up peel snap;
back G-string pull out snap back + butt jiggle; butt poke squish;
untie halter cups drop; hard panel pull stretch.

Measured peaks: panel disp mean 0.33/max 0.54, skin median 149mm at peel
(was ~6mm worn); cups disp mean 0.25, skin median 237mm pulled down;
halter skin median 4mm throughout (flush); underband skin median 5mm.

## Defects plain
- T-pose, grab ring instead of hand, low-res render upscaled (270x480
  Cycles 6 samples, interpolated to 15fps) — shared-CPU limit.
- Tear stitches did not break this run (9/9 held); caption corrected to
  hard pull. Untie drop modest.
- Fabric stretch still rubbery at peak pull (strain p99 ~2.5 on tiny
  edges); cloth self-collision off, body collision on.
- Panel basis anatomy protrusion is the known anatomy item, unchanged.
