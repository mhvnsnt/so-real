# Leonida v28 Megami A2 + Flora + sole-lock (Dec 24, 2026)

Owner: put A2 Roses & Bows instead, fit hair correctly (still floating),
how was Adri hair attached; afro saved swappable; free DAZ G8/G9 afro
physics search pictures only no paid; foot floating permanent fix;
exporter audit, broken exporter banned locked unused top level only.

## How Adri hair was attached correctly (plain)
adri-hair1.glb already contained the full rig with Hair1 bone-parented
under head, seated exactly as source/first-shown picture. v1-v4 deleted
the rig, re-parented and guessed forward/pitch/scale = floating bald
wig. v5 fix owner approved perfect: STOP touching it. Source hierarchy
untouched, hair follows animated head by exact matrix delta from rest,
lag physics composed on source pose, roots pinned, no shell.

## Megami A2 + Flora, same law
Every A2/Flora part carries the same Parvati skeleton as her body.
v27 stills kept parts on own older-base armatures + guessed offsets
(Flora -120mm, gauntlets x0.80) = floating. v28: single body rig drives
body+Flora+A2, conform bind per-vertex weighted rest-transform
part-bone -> body-bone (DAZ Transfer Utility / retail skinned-part
method), source weights untouched, no scale/offset fit. Weighted
groups on body bones: Flora 20/20, pantie 6/6, garter 8/8, stockings
11/11, choker 7/7, gauntlets 46/46 (render asserts, fails loud).
Exporter rename clavicle.L/R -> LeftShoulder/RightShoulder remapped
names only. Conform max displacement pantie 24mm, garter 37mm,
stockings 68mm, choker 123mm, gauntlets 200mm, Flora 192mm.
Flora lag physics on source hair bones roots pinned. Afro SAVED
swappable MEG_HAIR=afro (v27 reseat+sheen), A1 saved MEG_OUTFIT=a1,
exclusive switches never stacked. See EXPORTER_AUDIT.md lock list.

## Proof
universal-walk-leonida-v28-megami-trio12.mp4 frames 10-21 contiguous
idle->blend->walk, native 1280x720 12fps 1.0s CRF16 sha256 c5b28dab...
Above v20 floor: SAMPLES2 ATHR0.08 BOUNCES4 OIDN tex512/girl768/
prop384/ped768 QUALITYGATE pass, no grain eye-checked f10/f11/f18 +
contact sheet. Megami centre A2 pantie/garter/stockings/choker/black
gauntlets fitted, Flora seated long waves+bangs, regal walk kept,
Dani avoidance kept. Chunk exact, not full 60f.

## Foot floating permanent fix
Root cause: FLOORGATE only lifted on penetration, never lowered a
floating root; foot-IK/self-collision ran after it; sole readings
printed never asserted. Fix baked in pose_all (still/anim/bake):
SOLE-LOCK-GATE last grounding step, evaluated lowest sole vs drawn
surface, root shifted to +4.0mm clearance exactly, re-measured,
render FAILS outside 1-7mm. Measured corrections e.g. Kiriko sunk
-16.2mm -> +4.0, Megami -17.1 -> +4.0, Adri floating +9.2 -> +4.0.
Old penetration clamp stays pre-IK safety only, locked unused as sole
grounding. FOOTIK sole_clear readings remain diagnostic (ankle-based,
pre-lock), sole-lock is law.

## Free DAZ afro search
afro-candidates/REPORT.md + contact sheet. No legitimate free DAZ
G8/G9 afro dForce strand product exists; paid excluded not presented,
pirate copies excluded. Only free G8 dForce curls: Dingo's Wild Curls
G8F Renderosity Freestuff 86422, exact picture owed via live browser.
Free CC0 Mint Afro GLB pictured, static no physics. Held MakeHuman
afro01 CC0 static. Afro option stays saved meanwhile.

## Defects plain
Chunk 12f not 60f; 12fps; no voice; Megami face dark/hair over face
under sun, white cap patch forehead; gauntlets spiky at fingers;
lashes hidden refit owed, tiger eyes owed; self-collision approx
min -10.4mm Megami resting contact eye-checked no clip; foot slide
readings high in blend (lock releases), stride tune owed; temporary
CC0/CC-BY city never claimed GTA/Steam, no readable GTA own-copy
folder, SixNG/OpenVI pipeline wired.

Ranked next: 1) owner verdict A2/Flora + face light/hair-over-face;
2) full 60f trio; 3) Dingo exact picture live browser / Mint afro fit;
4) lash refit + tiger eyes; 5) Pond/Eirie + voice.

- Muse Fringe
