# Kiriko v4 — back fishnet hole fixed + self-collision wired (2026-12-19)

Owner order: big hole at back of pants/bottoms/fishnets by butt crack, thighs
meeting, pelvic area — fix it; measure hips/legs/thighs/waist; name and wire
the industry system where skin/muscle/fat/bone hands do not phase through
wide hips; stop repeating hand-clipping on wide-hip models.

## Answer: what it is called
**Character self-collision** — Physics Asset bone capsules (Unreal), exact-mesh
SDF/BVH skin collision, soft-body flesh + jiggle secondary motion (Chaos Flesh,
DAZ dForce smoothing/collision offset), cloth collision thickness (Marvelous/
CLO, XPBD projection, IPC barrier), contact-IK/Jacobian slide. Full standard:
SELF_COLLISION_STANDARD.md, landed docs/ in so-real.

## Hole root cause (measured, magenta geometry diag)
Not alpha, not texture: tights GEOMETRY had missing coverage at back
glute-fold/crack/inner-thigh (325 boundary edges in back zone; skin showed
through where no garment faces existed). Fix: coverage shell from her own
body surface over uncovered zone (1,254 uncovered faces, 2,539 with 6-ring
tuck-under dilation, 1,481 verts), offset 4mm along normals = cloth collision
thickness, exact body vertex weights, fishnet atlas UV at garment diamond
scale, tattoos stay on skin underneath, body whole. Coverage gate after:
0 uncovered faces in zone (was 1,254).

## Measurements (bind pose, slice hull/extents)
Hip width 64.4cm, depth 43.0cm (z 0.88); thigh circumference 80.6cm each
(z 0.72); waist slice hull ~79.8cm (z 1.22, approx); height 180.5cm incl hair.
That hip/thigh volume is why capsule colliders failed: surface ~230mm from
thigh bone axis, hands were 68-112mm inside the hip before solve.

## Self-collision wired (generic, all wide-hip models)
self_collision.py: exact evaluated skin-mesh BVH collider (pelvis/thigh/glute/
abdomen), hand/finger auto-discovery Genesis/Mixamo/UE/VRM, smallest
collar+shoulder+forearm Jacobian rotation, horizontal slide, lift penalised
x4, clearance 8mm, 80 iterations. 60 frames: penetration before up to
1,301/1,301 verts/hand worst -112mm; after 0 verts on 55/60 frames, worst
residual 9 verts at -2.1mm (L, 1 frame) / 3 at -1.9mm (R, 4 frames), named.
Hands rest/slide on hip-thigh surface eye-checked front/back; pose not lifted
(idle lift <=2.4mm, walk swing max 16.2mm).

## Video
kiriko-selfcollision-v4.mp4 5.0s 360x450 native 12fps 60 real frames,
sha256 da9fd1b2... Back pelvis closeup idle/walk, back walk, front hands/hips.

## Defects plain
- Patch seam + fishnet diamond discontinuity visible in back closeup; small
  skin slivers remain at glute fold edge. Hole itself is filled/solid.
- Top cup still smaller than bust, underbust shows (known).
- Boot back seam/heel skin patches remain.
- Residual sub-2.1mm hand penetration on 5/60 swing frames (above).
- Flesh indent/jiggle on contact + finger curl on contact not yet; solver is
  contact-IK projection, not full soft-body flesh sim.
- No GTA VI/WWE engine code held; same method class on held parts, labelled.
- XXXSL not landed (repo over size quota, previously verified).

Next ranked: 1) run generic solver in Eirie/Pond/Adri/Megami scenes,
2) flesh indent + finger curl on contact, 3) patch seam UV blend + cup fix.
