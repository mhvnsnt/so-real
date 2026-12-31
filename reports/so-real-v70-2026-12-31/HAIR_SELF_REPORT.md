# So Real v70 Lane B — hair rooted + self-collision — Muse Fringe

Owner rejected v69: Adri Hair1 coming off head entering car, no
self-collision visible. Both are real, measured below. Fix is a standalone
patch (`hair_self_patch.py` + `measurements.json` in this folder) for the
coordinator to apply to scene_v70.py. scene_v69.py untouched, no render,
no repo land. Plain limit: source GLBs and Blender are not on this machine
(workdir swept), so the patch is syntax-checked and key-transform-tested
only; every number marked "est." must be dense-gated in-engine before any
proof claim. Laws applied: restore exact / source hierarchy untouched,
no flat procedural substitute, self-collision whole topology zero
penetration, gate on deformed mesh, fix only the broken segment.

## 1. Root cause, measured

Hair follow itself is correct v5 method (`apply_entry_pose`):
`HAIR_RIG.matrix_world = head_now @ HEAD_REST_WORLD^-1 @ HAIR_REST_WORLD`
— exact head delta, source hierarchy (Hair1 bone-parented under `head`
in Adri Rig.002, 31,444 verts after 0.30 bake-decimate) untouched.
Then v69 breaks it, lines 2673-2677:

```python
HAIR_RIG.matrix_world = (Translation(_hw) @ Rotation(_ht, left_w)
                         @ Matrix.Scale(_hs, 4) @ Translation(-_hw)
                         @ HAIR_RIG.matrix_world)
```

Uniform scale + rigid tilt about the head-joint translation
(DEF-spine.007), applied to the whole hair rig object. Every scalp/root
vertex is pulled toward the head joint by `(1-hs) x distance`. Measured
standing (collision_v69_keyframes.json, car-local, scale 1.0557): head
joint z1.437, scalp top 1.610, hair top 1.655 (230mm world above head
joint), hair bottom 1.006, hair length 685mm world, hip->head 0.697 local.

| u | hs | volume left | scalp-top sink | root@120mm sink | rigid tilt | tilt chord@120mm |
|---|---|---|---|---|---|---|
| 0.39 | 0.60 | 21.6% | 92mm | 48mm | -16deg | 33mm |
| 0.42-0.425 | 0.50 | 12.5% | 115mm | 60mm | -22deg | 46mm |
| 0.4375 | 0.44 | 8.5% | 129mm | 67mm | -30deg | 62mm |
| 0.44 | 0.40 | 6.4% | 138mm | 72mm | -32deg | 66mm |
| 0.44375 | 0.34 | 3.9% | 152mm | 79mm | -38deg | 78mm |
| 0.47-0.51 | 0.52-0.54 | ~15% | ~108mm | ~56mm | -20deg | 42mm |
| 0.55-0.81 seated | 0.65 | 27.5% | 80mm | 42mm | -20deg | 42mm |
| 0.875 exit | 0.44 | 8.5% | 129mm | 67mm | -30deg | 62mm |

Full 45-key table in measurements.json. That is the near-bald/off-head
read: the cap sinks 80-152mm into the skull so scalp skin shows through
where hair was, the hairline/side roots move 42-79mm off their scalp
seats, and the rigid tilt simultaneously lifts one side of the hairline
off the forehead while burying the other. It is not drape; no strand,
card or cloth behaviour exists in the entry path — HAIR_SRC_POSE is reset
every key, killing even the walk lag, so the shrunken cap moves as one
rigid lump. The GTA `HairScale -0.275` layout parameter cited as cover
does not justify this: its semantics are unverified in held sources, and
even read as "scale 0.725" it is nowhere near 0.34, and a retail hair
scale acts on hair bones/cards seated on the scalp, never by dragging
roots through the skull.

Two more defects in the same block: (a) HAIRGATE (root offset err <5mm)
runs only inside pose_all walk, before the entry override, so entry hair
is never gated — the one gate that would have caught this is bypassed by
construction; (b) bake mode stores hair loc/quat only, silently dropping
the scale, so a baked entry would not even reproduce v69.

## 2. Can this car work at hs=1.0? Yes, with posture/path change

Measured anchors local: cushion top 0.237, backrest top 0.491,
floorboard 0.097, roof underside 1.14, roof bow (InteriorPillar) ~1.04,
ground ~-0.13. Cushion->roof 0.903 local = 953mm world.

- **Seated: already fits.** v69 seated head z0.866, hair top 0.998 at
  hs0.65, clearance 142mm local wasted. At hs=1.0 est. hair top 1.068,
  clearance ~72mm local / 76mm world. Effective torso angle is ~40deg
  (head-pelvis dz 0.536 / 0.697), not the authored spine -54. The seated
  binding constraint is not the roof, it is rear drape: unscaled hair
  reaches ~460mm local below/behind the head joint into headrest/
  seatback space (backrest top 0.491). Hair must fall in front of the
  headrest, over the shoulders — drape/gather, section 3.
- **Aperture: posture change mandatory.** u0.43 head z0.951, hs=1.0 hair
  top est. 1.151 vs bow 1.04 = 111mm local excess. Fix in patch keys:
  pelvis -30mm, spine +8, roll to -22..-42 (head sideways, hair-top
  z-offset scales by cos(roll)), chin tuck head -6, stay rolled until
  head is inside, and spread the u0.44375 spine flip (+48 -> -53 in
  0.00625u = 0.03s, a visible snap and the worst hs key) into <=20deg
  steps with inserted keys. Est. head drop ~110-130mm local; dense gate
  decides, opt loop adjusts per key.
- **Upright seated is impossible in this car at any hair setting:**
  upright hair top 1.245 local vs roof 1.14; even bare scalp 1.20
  exceeds it. Roof needed for upright hs=1.0: >=1.265 local
  (cushion->roof >=1.028 local / 1085mm world), i.e. +125mm local over
  current. Recline-40 needs roof >=1.102 local; current 1.14 passes with
  38mm margin. Aperture bow needed unchanged-posture >=1.17 local.
- **Verdict:** keep CarConcept, hs=1.0, reclined seated + deeper rolled
  duck + gathered drape. A taller real car (SUV/van cabin, cushion->roof
  >=1085mm, aperture top >=~990mm above cushion) is required only if the
  owner wants upright seated posture or an un-ducked entry; it is not
  required to fix the hair. No taller-cabin variant is held in scene
  assets (v69 report), so swapping cars is a fetch/build lane, not a
  tweak — do not hand-build a taller fake cabin.

## 3. Fix design (hair_self_patch.py)

1. `v70_keys(ENTRY_KEYS)`: hs=1.0 and rigid tilt=0 on all keys (asserted),
   adds `drape`/`gather` per phase (aperture 0.85/0.90, seated
   0.75/0.35, walk 0.25/0), posture deltas above, unfold spread.
   45 -> 56 keys, max adjacent spine step <=20deg in the flip zone.
2. Delete the tilt/scale block in apply_entry_pose; after the head-delta
   follow call `apply_hair_rooted(k, left_w, face_w)`.
3. Solver: reset exact HAIR_SRC_POSE; seg0 root bones never rotated
   (pinned exact scalp delta); seg>=1 chain bones rotate only, root->tip
   two passes, toward gravity blended by drape x (seg/maxseg)^1.2, plus
   gather (sweep back + toward centreline — hair gathered behind
   shoulders entering, volume kept, silhouette narrower), plus collider
   push-out from BVHs of seat/headrest, roof/pillars/cage, door, dash/
   wheel, windshield, Adri body+garment (shoulders/back/chest), margin
   55mm. Per-joint clamp 35deg. Rotations only => chain lengths, card
   area and volume preserved by construction; nothing shrunk, deleted,
   hidden or re-parented. Deterministic and bakeable; no cloth-sim
   dependency, no procedural substitute hair.
4. Bake must store full HAIR_RIG matrix + all Hair_* pose-bone
   quaternions per frame (v69 loc/quat-only bake drops drape).
5. If dense gate fails at a key, tune that key's drape/gather/pelvis/
   roll in the opt loop (existing opt69 pattern). Never reintroduce hs.
   Coordinator first print: `hair_chains()` chain/seg names — parser
   assumes Hair_<chain>_<seg> from pose_all lag code; if names differ,
   fix the parser, not the hair.

## 4. Self-collision audit: gates vs claims

What pose_all actually gates (trio walk only, before entry override):

- `self_collision()`: analytic hip ellipsoid + thigh/torso capsules vs 6
  forearm/hand bone-centre points, 28mm margin, shoulder push-out.
  Assert allows worst >= -90mm (Kiriko/Adri) / -170mm (Megami) of approx
  penetration. Not zero, not mesh.
- `_megami_exact_self_collision()` (runs for all trio despite name):
  9 points/girl (4 forearm, hand, 4 fingertip .03; radii 36/28/11mm) vs
  body BVH excluding arm-weighted polys, Jacobian/coordinate-descent
  solver. Assert >= -25mm: 25mm penetration passes. No thumb, no finger
  .01/.02 segments, no upper-arm/elbow points, no garment/hair collider,
  no thigh-thigh, arm-torso mesh, breast, shin, head/face checks.
- Order: self-collision runs before sole-lock root shift (up to 120mm
  asserted bound) and before hair follow/lag; final rendered pose is
  never re-gated. HAIRGATE precedes lag rotations, and lag rotates seg0
  roots (amp 0.25) ungated. Kiriko mask follow, Megami Flora (import-time
  bbox seat check only) and afro: no per-frame gate.
- FLOORGATE/SOLE-LOCK: trio lowest sole point vs drawn surface, asserted
  1-7mm — real, but single point, floor meshes only, Adri entry feet
  ungated (ankle residuals printed, never asserted).
- TRIOGATE measures nothing: separation from TRIO_OFF constants, prop
  clearance from analytic walk_dist. No mesh, no actual positions.
- Dani/Lilith: PEDAVOID capsule r0.25 vs 20 prop circles + ped-ped RVO,
  asserted >30mm. No self-collision, no mesh vs props/buildings/ground,
  no trio-vs-ped, no model-vs-traffic anywhere.
- Entry: Adri body+garment+hair vs DRIVE_CAR exact BVH overlap, zero
  pairs, dense 241 samples — genuinely strong for Adri-vs-car. But Adri
  entry self-collision (hands/forearms/fingers vs thighs/torso/face,
  hair vs face/scalp/shoulders/clothes) is entirely absent because the
  entry override runs after pose_all gates; Kiriko/Megami/Dani/Lilith vs
  car/props/buildings/ground mesh: absent; Adri vs ground/buildings/
  props/traffic/cafe in entry: absent; claimed contacts (hand-rim,
  butt-cushion, feet-floorboard, back-seatback) never asserted — hand
  residuals 114-272mm at several keys are printed only. Signed-distance
  estimate saturates/false-negatives on concave shells (v69 admits);
  overlap pairs are authoritative but say nothing about contact quality.
- v68/v67 reports quote "exact self-collision Kiriko +4.0 / Megami -3.8
  contact / Adri +19.1mm" — that is the 9-point hand/forearm check at one
  t, not whole-body self-collision. Claim must shrink to match or gate
  must grow; patch grows the gate.

## 5. Dense gate method (in patch)

`measure_v70(u, models, world)` per sample; dense u step 0.0025 (401) +
60 frame positions + all key u, on final baked keys, same standard as
v69 car gate. Pair classes, every pair named in output:

- HARD (zero BVH overlap pairs AND signed >= -1mm): model x model
  (trio+Dani+Lilith, body/garment/hair each), model x props/buildings/
  traffic, hair x car parts.
- CONTACT (signed >= -3mm, ray-parity signed distance, contact samples
  counted; claimed contacts must exist): garment x own body, hair x own
  body/garment, model x car, model x ground. Claimed-contact list
  coordinator adds: butt-cushion, back-seatback, feet-floorboard,
  hand-rim/handle at keys where contact is claimed — if residual says
  no contact, the claim is dropped from the report, not the gate.
- Hand points: forearm x5 + hand + every finger/thumb segment bone
  point vs own body (arm-excluded collider tree), garment and hair;
  signed - radius >= -1mm, zero penetration, contact named per point.
  Missing body_collider_tree fails loud, never silently passes.
- Hair rooted: root offset err <=2mm vs rest scalp delta, seg0 rotation
  err <=0.5deg, extent ratio sanity vs u0 hs=1 reference (shrink/delete
  tripwire; drape legitimately reshapes bbox, hence wide band).
- Report per sample: worst pair named, overlap pairs, signed min mm,
  contact count. Zero penetration is the pass; "contact" readings in
  -3..0mm are named contact, not hidden inside a percentage.

Cost note: full pair matrix x 461 samples is heavy; bbox pre-filter
(±0.30m, v69 method) and cached static BVHs (door/wheel/traffic rebuilt)
keep it in opt69 territory. Run HARD model-model/world at step 0.005 if
needed, but Adri entry pairs + hair + hand points stay at 0.0025.

## 6. Patch instructions for coordinator

1. Copy scene_v69.py -> scene_v70.py. Paste/import hair_self_patch.py
   after ENTRY_KEYS/apply_entry_pose definitions; `install(globals())`.
2. `ENTRY_KEYS = v70_keys(ENTRY_KEYS)`; delete tilt/scale block; call
   `apply_hair_rooted(k, left_w, face_w)` after head-delta hair follow.
3. Build models/world dicts (visible meshes only; body_collider_tree per
   model reusing v69 arm-excluded poly cache); entrycheck calls
   measure_v70(u) after apply_entry_pose(u), fails on any fail entry.
4. Opt loop per failing key: drape/gather first, then pelvis/roll/spine,
   never hs. Re-gate dense on baked keys, then zoom eye-check hairline,
   scalp coverage, headrest drape, hands, feet at aperture/seated/exit
   keys before showing owner. Movement proof video, normal speed.
5. Bake full hair matrix + pose-bone quats. Update report claims to
   exactly what the gate measured, contacts named.

## 7. Risks

- Untested in-engine here (assets/Blender absent): bone naming, headrest
  geometry, and est. clearances must be verified; first dense run will
  likely need per-key tuning. That is the opt loop's job, not a reason
  to restore hs.
- Hair cards are decimated to 0.30; aggressive joint rotation can twist
  cards or open scalp gaps at chain roots — seg0 pin + 35deg clamp +
  zoom gate are the guards; if cards break, reduce drape per joint and
  add passes, never scale.
- Gather sweeps hair behind shoulders; from the wide proof camera this
  must still read as full Hair1 volume, not tied-back different hair —
  eye-check against standing reference side by side.
- Seated recline ~40deg effective remains forced by this cabin; if owner
  rejects recline itself, that is the taller-car fetch lane (section 2
  numbers), plainly separate from the hair fix.
- Full pair-matrix gate cost; bbox filter + cache, do not cut pairs
  silently — any pair dropped for speed gets named in the report.

— Muse Fringe
