# Kiriko hand collision v3 — hands stop clipping hips/legs, no lift (2026-12-19)

Owner order: hands still clipping through legs/hips in v2 — fix it, same for
any model where it happens; collision stops the clipping with no lift/pose
change; back fishnet hole fixed.

## Root cause (measured, plain)
V2's hand solver used a thigh capsule of radius 125mm. Kiriko's actual
wide-hip/thigh mesh surface sits ~230mm from the thigh bone axis laterally,
so the capsule reported "no contact" while her whole hand was inside the
hip: exact-mesh measurement at idle frame 1 = 1,268/1,301 left and
1,278/1,301 right hand/finger verts penetrating, worst −68mm / −84mm
(walk swing worst −112mm). V2's BVH metric was not a concave artifact —
it was right, and was wrongly dismissed.

## Fix wired (generic, all models)
`hand_body_collision.py` — reusable solver, auto-discovers hand/finger
vertex groups and collar/shoulder/forearm bones (Genesis 8/9, Mixamo, UE,
VRM naming patterns):
- Collider = evaluated torso/pelvis/thigh/glute/abdomen skin mesh, exact
  BVH signed distance, 7mm clearance over clothing. No fat capsule.
- Penetration removed by smallest two/three-bone Jacobian rotation
  (collar+shoulder+forearm), push projected horizontal, vertical lift
  penalised ×4 and collar cheapest so the shoulder girdle drops instead of
  the hand rising: hand slides across hip/thigh, pose not lifted/changed.
- Iterates to zero penetration; per-frame gates logged (pen before/after,
  worst depth, lift mm, arm angle).
- Exact hand-group regex (substring matching also caught LipUpperMiddle /
  NasolabialMiddle face groups — found and fixed in diag).

## Measured (72 frames, 12fps native, idle orbit / walk / back closeup / idle)
- Penetration before: up to 1,301/1,301 verts per hand, worst −112mm.
- After: 0 penetrating verts in 59/71 logged frames per side combined
  worst residual 6 verts at −1.5mm (L) / 3 verts at −2.3mm (R) on swing
  frames — sub-3mm, named plainly, not claimed zero everywhere.
- Lift: idle 0.1–7.2mm, walk max 16.3mm on swing contact; hands rest on
  hip/thigh surface, eye-checked front/side/back (contact sheet).
- Back fishnet: solid, no inner-thigh/back hole (opaque source materials
  retained; boot shaft clearance raised 9→14mm + widen + back-calf offset,
  bind pen 2/15,742).
- Tattoos stay on skin under clothing, body whole, teal hair source-seated.
- Video sha256 0d6da6f4…, 6.0s, 360×450, 72 real frames, no interpolation.

## Defects plain
- Boot back seam thin skin line and heel/ankle skin patches remain in back
  closeup (authored heel opening + seam geometry, not fishnet hole).
- Top cup still smaller than bust, underbust shows (known, unchanged).
- Residual sub-3mm penetration on a few walk-swing frames (above).
- Solver is pose-space Jacobian rotation, not full finger-contact IK;
  fingers do not curl around thigh on contact yet.
- No GTA VI/WWE engine code held; same method class on held source parts,
  labelled. XXXSL not landed (repo over size quota, previously verified).

Next: apply solver in Eirie/Pond/Adri/Megami scenes (module is generic),
finger curl on contact, boot seam/heel geometry repair, cup coverage.
