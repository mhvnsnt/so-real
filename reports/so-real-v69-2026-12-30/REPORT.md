# So Real v69 — vehicle entry/exit + collision gate

Muse Fringe, scene/collision lane + fix lane. Authored reconstruction,
plainly: no GTA clip, mesh or fragment is held (source lane: readable GTA
install 0). Phases, anchors and parameters come from
`SOURCE_VEHICLE_ENTRY.md`; the animation itself is authored keyframes in
`scene_v69.py` (`ENTRY_KEYS`, 45 keys, car-local unscaled coordinates)
driving door hinge, root/pelvis path, two-bone IK legs and arms,
spine/roll/head, hair tilt/scale, steering wheel rotation.

## Sequence (5.0s, 60 frames, 12fps, u = t/5)

align/approach (u0–0.09) → d_open_out, door hinge to authored 62° full-open
(u0.09–0.18, step-back key u0.135 so the swing clears her; source gives
swing ratio 0..1 only, degrees authored from car geometry — 44° left the
window frame in the duck path) → get_in: crouch at aperture (u0.35–0.415),
sit-sideways deep duck, legs tucked into footwell (u0.42–0.4375),
sideways-roll unfold under the roof bow (u0.44–0.45), swing/centre legs
with knees splayed outboard of rim and seat base (u0.47–0.53), pelvis to
seat anchor (0, −0.74, 0.33) local, feet floorboard ankles
(±0.09, −1.20/−1.24, 0.20), door pushed shut during swing (u0.45–0.64;
seated centre-drive hand cannot reach inner handle, measured residuals
485–666mm when tried, so no hand-on-handle seated close is claimed) →
in_seat steer, wheel −32° with hands following rim targets (u0.64–0.78) →
exit reverse: door opens seated (u0.78–0.81), swing out, sit-sideways,
stand clear, d_close_out step-back (u0.97) to 0° at u1.00. Final rendered
frame is u=0.9833, door still a few degrees ajar with hand pushing; fully
closed u1.00 is measured but not a rendered frame — named defect.

Source parameters used: driver seat index −1; door indices dside_f=0 etc.;
GTA6 taxonomy align → enter → in_seat, exit separate; GTA5 vocabulary
d_open_out → get_in → d_close_in → in_seat steer → d_open_out → get_out →
d_close_out; UseDoorOscillation / UseSteeringWheelIk vocabulary;
SteeringWheelOffset (0, 0.35, 0.32) stock-layout parameter checked against
scene wheel centre (0, −0.934, 0.654) local; seat HairScale −0.275 stock
example → authored hair scale 0.34–0.65 during aperture/seated, labelled
compression, not source-exact. Timing compressed to 5s proof vs source
timing scale (entry ~4.5s + exit ~3.8s); labelled compression.

Exact GTA6 ped capsule (DurtyFree gta-vi-data-dumps pedCapsules.json HEAD
0c7751eb): standard_female Radius 0.25m, HeadHeight 0.74 above root,
KneeHeight 0.2, CapsuleZOffset −0.75, GroundToRootOffset 1.0,
ProbeRadius 0.1, mass 77.69kg; capsule segment z 0.25..1.74m female r0.25.
SET_PED_CAPSULE native 0x364DF566EC833DE2 shrink during get_in/out noted.
The exact-mesh BVH gate below is stricter than the capsule; capsule
clearance was not separately measured — named gap.

No taller-cabin/wider-aperture car variant is held in scene assets (only
Khronos CarConcept duplicates; pack models are Adri/Kiriko/hair/garment),
so the same centre-drive CarConcept was made to work. No procedural fake,
no camera hiding, hair/garment never deleted. Defaults locked: Adri
rainbow outfit + Hair1, Megami Flora + A2, Kiriko source outfit, trio
walks, sole-lock, cafe, no floating panels.

## Collision method

Blender headless exact evaluated-mesh BVH overlap pairs: Adri body +
garment meshes + Hair1 vs every nearby DRIVE_CAR mesh part (body, door,
seat, wheel, dashboard, floor, glass, tires; bbox-filtered ±0.30m). Zero
overlap pairs is the gate. Signed nearest-surface estimate per group is
secondary: it saturates and gives false negatives on concave cabin
shells, so overlap pair counts are authoritative and are not mm depth.
Trio self-collision and sole-lock gates run unchanged in `pose_all`
before the Adri entry override; cafe v68 untouched; drive-car glass made
transparent (alpha 0.14, v68 method) for proof visibility, labelled.

## Penetration before

- v68 drive pose: **7,991 pairs** (hair vs windshield/gasket/cage/pillars
  dominant), door 50.4°, hand residuals L154mm / R266mm.
- v69 starting keys (re-measured this lane, `collision_baseline_current.json`;
  the previously saved JSON was stale): zero at u0, 0.09, 0.18, 0.27, 0.72,
  0.91, 0.94, 1.00; residual u0.35 21, u0.39 1,218, u0.43 792, u0.47 155,
  u0.51 100, u0.55 623, u0.58/0.64/0.78 28, u0.85 202, u0.88 790 pairs.

## Penetration after (fix lane, final baked keys)

**Zero exact-mesh BVH overlap pairs at every sampled point:**

- All 19 proof keys u0, 0.09, 0.18, 0.27, 0.35, 0.39, 0.43, 0.47, 0.51,
  0.55, 0.58, 0.64, 0.72, 0.78, 0.85, 0.88, 0.91, 0.94, 1.00 — 0 pairs
  each (`collision_v69_keyframes.json` / `collision_v69_check.json`,
  entrycheck worst_overlap 0, depth estimate 0.0mm).
- Dense transition sampling step 0.005 (201 samples) plus all 60 rendered
  frame positions u=(f−1)/60 — 241 samples, **241 zero, worst 0 pairs**
  (`collision_v69_dense_final.json`), measured on the final baked
  `ENTRY_KEYS` in the shipped scene, not a candidate overlay.

How, plain: door 44°→62° with step-back keys during swing; crouch/sit
pelvis lower and outboard with spine fold 64–80° and roll duck; legs
tucked into footwell instead of feet-on-ground sit (shins crossed sill);
sideways-roll unfold keys (roll −50° at u0.44) so head/hair pass under the
InteriorPillar roof bow (z~1.04) instead of through windshield/roof;
seated roll 7° + spine −54° clears pillar strip, ankles 4cm forward clear
thigh vs lower rim; per-key knee-pole fields (kpf/kpz/kpl) keep knees
over sill / splayed / under wheel; leg centring timed u0.5075–0.52 with
knees outboard of rim and seat base; exit mirrors entry. Interpolation
default bug fixed: absent knee-pole fields previously interpolated toward
0 and flipped knees at u0.55.

Root cause of the difficulty, plain: 1.76m Adri + long Hair1 in a
centre-drive concept car with 1.14m roof underside. Upright seated
hands-on-wheel with head/hair clearance is geometrically impossible in
this car; seated pose uses pelvis forward on cushion, spine recline −54°,
roll 7°, hair scale 0.65. Hands target rim lower sides offset +0.34m
rearward of rim plane (fingers reach, hand bone behind rim — visual gap
named defect; hand-target residuals 0mm seated/steer, 114–208mm at
standing/duck keys, 164–272mm at full-open step-back keys where the hand
releases the door). Adri entry pose is not sole-locked (authored in-car
path); trio walk gates unchanged before override.

## Quality / proof

1280×720, SAMPLES2 anim, ATHR 0.08, BOUNCES 6, OIDN, TEXCAP1024 (OOM
guard), no burned-in labels, no floating panels. Proof:
`so-real-v69-entry60.mp4` (full60, 12fps, 5.0s), `contact-sheet.jpg`
(frames 1,6,11,16,21,26,31,36,41,46,51,56,60), `zoom-door.png` (f14),
`zoom-seat.png` (f27), `zoom-hands-head.png` (f44), `zoom-feet.png`
(f33), `still-seated-wide.png` (f44). Eye-checked contact sheet + zooms +
frames 4/11/17/21/26/31/36/44/49/54/60: approach, door swing clear of
body, duck under roof rail, seated recline head/hair below roofline, door
closed seated, exit reverse, stand clear; no visible clipping in checked
frames, matching BVH zero.

Defects plain, eye-checked: hair compression (hs 0.34 at unfold, 0.50–0.54
duck, 0.65 seated) reads near-bald scalp in duck/seated zooms — hair is
scaled, never deleted, but it is the biggest visual defect; hands not
clearly on rim from wide camera (arm reaches toward wheel, hand behind
dash/door, +0.34m offset); feet on floorboard not visible from wide
camera (door/dash occlude; ankle targets + BVH zero are the check, visual
feet proof weak); final rendered frame door a few degrees ajar (closes at
unrendered u1.00); traffic cars pass close behind/alongside and an orange
spiky trio element enters left edge late frames (scene defaults, untouched);
5s timing compressed; capsule clearance not separately measured.

## Ranked next steps

1. Hair: cloth/strand compression or taller-cabin car variant so hs can
   stay ≥0.8 through aperture; re-gate dense.
2. Hands-on-rim: reduce rim offset toward 0.12m with finger-curl hand
   pitch, gate wheel pairs + zoom eye-check together; closer proof camera
   for hands/feet.
3. Capsule gate: measure exact female capsule r0.25 segment vs car per
   frame alongside exact mesh.
4. Longer timing cut at source scale (~8.3s) once hair/hands improve;
   render u1.00 door-closed end frame.

— Muse Fringe
