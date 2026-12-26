# Universal Walk Leonida v35 — Cape graft + shot-bake fixed FULL60
Signed: Muse Fringe. Date: 2026-12-25.
Owner Dec25 18:29: push merge main, bake needed only industry.

## Deliverable
- universal-walk-leonida-v35-cape-graft-bake-full60.mp4 60f 5.0s native
  1280x720 12fps CRF16 sha256 ca663721...9dbe. Above v20 floor SAMPLES2
  ATHR0.08 BOUNCES6 glossy6 OIDN tex512/girl768 QUALITYGATE pass, no
  grain eye-checked f1/21/41/60 contact sheet.
- Shot bake DONE: trio_baked_action.json.gz 60f, 300 entries, 5 rigs;
  baked.blend keys inserted post-collection (181MB local, not landed).
## Cape graft
OPTIONS 7 categories default-best wired scene.py selectable
SO_REAL_OPT_<CAT>: cars/characters Fringe, sky ours_v33 HDRI 1.05 +
glossy bounces 6, grade merged warm (sat1.28 + Cape green fix),
buildings/streets/trees Fringe real PBR kept + Cape extruded neon
signs. Cape planner-box town NOT duplicated over approved street:
flat procedural regression, owner banned Dec23. Cape commits
6d4ba39d/5b43bc90/8df96b8d already origin/main additive.
## Shot-bake fix
Was: sequential exact-solver assert f33-35 -90mm, f37 -42mm.
Root: Jacobian normal flips deep in concave hip; keyframes inserted
in loop also contaminated next frame. Fix: collect-then-key;
multi-start coordinate descent (arm-first/finger-first, keep best,
soft objective worst-weighted, ray-parity deep sign check).
Deep frames now t2.17 +5.9, t2.75 +5.1, t2.92 -3.4, t3.08 -1.9mm.
## Bake needed only (industry)
Baked: shot action, walk templates/dials, sole-lock+quality gates,
tree pre-baked, hair decimate render-only, prop colliders.
Live unbaked: hair wind/collision, jiggle/squish, foot IK/ground
sensing, self-collision, ped RVO, traffic, face. No lightmap
(locks time-of-day, below GTA RTGI), PBR source kept full-res.
## Defects
Neon signs not visible f1/contact (placement/orientation owed);
gauntlets wing-like; Megami face shadowed Flora; lashes/tiger eyes
owed; 12fps; temporary CC0 city never GTA/Steam; no voice.
Next: owner verdict; sign placement; lash/tiger/gauntlet;
24-30fps/1440p ladder; Steam/GTA own-copy replacement.
— Muse Fringe
