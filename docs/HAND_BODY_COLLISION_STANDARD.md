# Hand/body + garment collision standard (2026-12-19, owner order)

Owner: hands must detect hips/thighs (Kiriko, Eirie, all wide-hip girls) —
slide/push across the body like real contact, never phase through. Clothing
tears/holes not in the source, crumbling/phasing shoes, fishnet back
inner-thigh hole: fix all, wire industry/retail method (WWE 2K26 / GTA VI
class / DAZ Genesis 8-9), push main, show fixed + upgraded.

## Root cause found (tears/holes)
Source Thea Hail garment materials are **OPAQUE** (verified in the GLBs).
The v1 render forced alpha-CLIP (threshold 0.35) on every material, punching
holes wherever the texture alpha channel was low: fishnet back calves and
inner thigh, top, boots. That was a render-setting defect, not source tears.
Rule: **never force alpha-clip on opaque source garments**; clip only
hair/brows/lashes. Texture downscale for render speed is fine; alpha mode is
not to be changed from source.

## Method wired (retail equivalents)
- Garment shell: exact-mesh BVH signed-distance solve vs region body mesh,
  authored clearance per part (top 11mm, tights 6mm, boot shaft 9mm,
  wristbands 4mm), Laplacian-smoothed displacement so no crumple spikes.
  Same family as 2K CAS shell fit / DAZ dForce collision offset / Marvelous
  garment offset. Body whole underneath, tattoos stay on skin under clothes.
- Weights: blurred over mesh edges (no hard bone-boundary crumple); boots
  height-banded foot/toe below ankle, shin above (UE Physics Asset / 2K
  rigid-part weighting) so shoes stop collapsing/phasing in walk.
- Hand-body: per frame, hand/finger verts (subsampled) vs evaluated
  pelvis/thigh/glute/abdomen BVH (mesh detection, not just capsules);
  penetrating hand rotates forearm (70%) + shoulder (30%) about their pivots
  along the surface normal so the hand slides/pushes off hip/thigh —
  RAGE/Euphoria + UE hand-IK contact behaviour, simplified to pose-space
  rotation. Generic: dominant-group hand verts + body region polys, works
  for Eirie/any wide-hip model with named hand/thigh/pelvis groups.
- Hair/body/clothes/environment collision: see Adri v6
  COLLISION_PHYSICS_STANDARD.md (bone capsules auto-fit to skin, clothes
  colliders expanded, environment AABBs).

## Honest limits
No GTA VI / WWE 2K26 engine code or meshes are held (Save Garage holds save
data only); this is the same method class implemented on held source parts,
labelled as such, never claimed as pulled engine code. Hand solver is
pose-space rotation, not full IK chain with finger contact; residual
penetration is measured and reported per frame in v2_stats.json.
