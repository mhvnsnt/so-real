# Pond bikini cloth physics v3 — glue/slime verdict fix — 2026-12-16

Owner verdict on v2: cloth detaches like glue/slime/sticky instead of
stretching like cloth. Sticky/slime behaviour kept as a separate material
option for later; this pass is fabric.

## What made v2 read as glue, and the fix
1. **Rest-shape hug**: v2 pulled contact cloth back to its rest shell
   every substep (straps 13%/substep) — adhesive detach. Cut ~4x
   (straps 3%, shells 0.4%) and paired with tangential Coulomb friction
   only; peel (normal direction) is free.
2. **Shape memory**: cut ~3x. Recovery now comes from elastic swim-fabric
   pre-tension (shells 3%, straps 10-12% shrink) through the constraint
   network, like real elastic, not a pull to a stored shape.
3. **Rubber stretch**: v2 strain p99 ~2.5-3.0. v3 asymmetric fabric:
   stiff in stretch (0.94), soft in compression (0.45) so excess fabric
   buckles into wrinkles instead of elongating; soft bending constraints
   (opposite-vertex pairs across shared edges) added. Rest strain p99
   1.26, pull peaks localized at grab patch.
4. **Kinematic drag**: grab was whole-piece positional lerp every solver
   iteration. Now a broad fingertip patch held after each substep solve;
   fabric tension distributes the pull and wrinkles form between anchors.
5. **Overdamping**: velocity damping cut; snap-back is crisp, not slime.
6. **Anchors**: garment structural seams pinned (underbust band, underband
   center, hip-strap fronts, cup bottom channel + apex, panel top
   corners, under-strip center, back-strip top); fabric between anchors
   is free cloth. Straps seated flush (halter skin median 5mm throughout).
7. Solver graph-colored Gauss-Seidel PBD compiled to C (libcloth.so,
   cloth_solver.c) — same math, fast enough under shared-CPU load.
   Blender native cloth was tried and rejected: it explodes into spikes
   on these thick shell meshes.

## Video
pond-cloth-physics-v3.mp4 — 19.4s, 540x960, 15fps, captions per beat,
bob default hair. sha256 52851aa57d90d6306c9ec087610616a211ca2530378cbbf283ce64ecac6a1f5e
Contact sheet eye-checked every beat: panel pull side fabric tension +
wrinkles snap back; cups down/up straps flush connected; back G-string
pull out snap back; butt poke; untie; hard pull.

## Defects plain
- T-pose, grab ring instead of hand, low-res upscaled render.
- Cups elongate noticeably at peak pull; grab-patch edge strain spikes
  on tiny edges. Tear stitches held 9/9 (caption: hard pull).
- Cloth self-collision off; body SDF collision on.
- Sticky/slime material variant not built yet — separate option later,
  per owner.
