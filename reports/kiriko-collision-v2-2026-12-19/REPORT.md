# Kiriko collision v2 — tears/holes, shoes, fishnet, hand-vs-hip/thigh (2026-12-19)

Owner order: fix clothing tears/holes not in source, shoes crumbling/phasing,
fishnet back inner-thigh hole; hands detect hips/thighs and slide/push, never
phase (Kiriko, Eirie, all wide-hip girls); wire WWE 2K26 / GTA VI class /
DAZ Genesis 8-9 industry colliders into repo main; show fixed + upgraded.

## Root cause (tears/holes/fishnet hole)
Source Thea Hail garment materials are OPAQUE (verified in GLBs). V1 render
forced alpha-CLIP 0.35 on every material, punching holes wherever texture
alpha was low — fishnet back calves/inner thigh, top, boots. Render-setting
defect, not source tears. Fix: garments/body OPAQUE, clip only
hair/brows/lashes. Rule documented in HAND_BODY_COLLISION_STANDARD.md.

## Wired
- Garment shell re-solve: exact-mesh BVH signed distance, authored clearance
  top 11mm / tights 6mm / boot shaft 9mm + widen / wristbands 4mm,
  Laplacian-smoothed displacement. Bind repair measured: brassiere 0 pen
  med 11.09mm, tights 16/16012 pen med 6.79mm, shoes 2 pen, wristbands 0.
- Weights blurred over mesh edges; boots height-banded foot/toe vs shin —
  shoes no longer crumble/collapse in walk (eye-checked walk frames).
- Hand-body collision: bone-capsule colliders (thigh/pelvis, UE Physics
  Asset style) + hand/finger verts; penetrating hand rotates forearm 70% +
  shoulder 30% along surface normal so hand slides/pushes off hip/thigh.
  Generic for Eirie/wide-hip models. BVH signed-distance metric reported
  large negative counts that contradict eye-check (hands visibly on
  thigh/glute surface, not inside) — metric is a concave-region artifact,
  named plainly, not claimed as proof.
- Tattoos stay on skin under clothing; body whole underneath; teal hair
  source-seated, untouched.

## Video
kiriko-collision-v2.mp4 — 4.5s, 360x450, native 12fps, 54 real frames,
no interpolation, sha256 ff06cafc… Orbit idle, walk, back inner-thigh/boots
closeup. Render cut short by VM restart at frame 54/72 (bust closeup segment
not rendered); repaired blend save was in the same interrupted run and did
not land — fix_v2.py in repo reproduces it from the v1 blend.

## Defects plain (eye-checked)
- Boot back calf still shows brown patches through shaft in closeup
  (frame 45) — geometry/backface issue not yet fixed; boot-test still failed
  to run. Gold trim jagged, heel skin visible (authored opening).
- Top cup still smaller than bust, underbust shows.
- Hand solver is pose-space rotation, not full finger-contact IK; BVH
  penetration metric unreliable as noted.
- No GTA VI/WWE engine code or meshes held (Save Garage = save data only);
  same method class on held source parts, labelled, never claimed pulled.
- XXXSL not landed (repo over size quota, previously verified).

Next: boot backface/geometry repair + re-render closeup, bust segment,
capsule radii tuned per-girl (Eirie), GLB export with attire toggle.
