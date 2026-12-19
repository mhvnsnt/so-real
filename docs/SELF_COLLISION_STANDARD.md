# Self-collision standard — skin/muscle/fat/bone contact (2026-12-19)

## What it is called (owner question, plain answer)
The industry term is **character self-collision** (self-intersection prevention),
built from these named systems:
- **Physics Asset / capsule colliders** (Unreal): capsules/ellipsoids fitted to
  each bone (thigh, pelvis, forearm, hand) so body parts collide as solids.
- **Signed distance field (SDF) / exact-mesh BVH collision**: contact tested
  against the real skin surface, not a guessed capsule — needed on wide-hip
  models where the surface sits far from the bone axis.
- **Soft-body / flesh simulation + secondary motion (jiggle)**: muscle/fat
  volume deforms and settles on contact (UE Chaos Flesh, DAZ dForce smoothing
  + collision offset, Marvelous/CLO cloth collision thickness, XPBD/PBD
  constraint projection, IPC barrier contact in film).
- **Cloth collision thickness/offset**: garments solve against the body SDF
  with authored clearance so fabric rests on skin, never inside it.
- **Contact IK / Jacobian projection**: smallest joint rotation that removes
  penetration, sliding along the surface — hand rubs/slides across thigh
  instead of phasing through or being lifted into a new pose.

## Wired here (all wide-hip models, generic module)
`self_collision.py` (from hand_body_collision v3, clearance 8mm, 80 iters):
auto-discovers hand/finger groups + collar/shoulder/forearm bones across
Genesis 8/9, Mixamo, UE, VRM naming; collider = evaluated pelvis/thigh/glute/
abdomen skin mesh exact BVH signed distance; penetration removed by smallest
collar+shoulder+forearm Jacobian rotation, push horizontal, lift penalised x4
— slide, never lift, pose unchanged. Per-frame gate: penetrating verts,
worst depth, lift mm. Applies Eirie/Pond/Adri/Megami/Kiriko unchanged.

## Garment coverage gate (hole class)
A garment hole is a coverage failure: body surface with no garment within
collision thickness. Gate: every body face in the garment zone must have
garment within 12mm; uncovered faces get a coverage shell from her own body
surface offset 4.5mm along normals with exact body weights (cloth collision
thickness method), fishnet UV region, tattoos stay on skin underneath.
Kiriko back glute-fold/crack/inner-thigh: 1,494 uncovered faces -> 0.

## Honest limits
No GTA VI/WWE 2K26 engine code is held (Save Garage holds no RAGE/Euphoria;
2K parts are held meshes). Same method class implemented on held source
parts, labelled. Flesh indent/jiggle on hand contact and finger curl on
contact are next layer, not claimed here.
