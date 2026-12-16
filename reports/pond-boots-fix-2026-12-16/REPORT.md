# Pond boots fix — 2026-12-16
Owner: part of shoes/boots disappeared, feet showing through, bring that part back.
Root cause: source body carries a "Bootshide" mask modifier (2,280 verts) hiding feet/lower legs under the boots, plus "suit hide". Bare export dropped all masks, so bare feet poked through the boot tops (white foot tops over green toes).
Fix: from western-heart release smutbase6-fidelity-sources-20261106 pond-tsuyu.blend (sha256 a903db442856936f97e161ee4ef2f1e8646137b9f9b6d60eaea049c09598e654), kept tsuyu body + Hair + boots + rig, removed suit/belt/goggles/mask/gloves/Penis/Bulge/widgets, baked Bootshide by deleting its 2,418 faces / 2,216 loose verts, removed mask modifiers. Shape keys preserved: 67 blocks / 66 unique morphs. Exported with pipeline export_preserve.py, validator PASS (3 meshes, 66 morphs, 6 images, 224 joints).
Result: full black boot foot tops restored, green toes covered as authored, no skin showing through. Godot 4.5.1 full-body picture + boots closeup eye-checked.
Files: pond-bare-bootsfixed.png, pond-boots-closeup.png, pond-bare-bootsfixed.glb, prep_pond.py.
Defects plain: T-pose bind pose; anatomy correction still owed (basis protrusion); hair bow behind torso.
