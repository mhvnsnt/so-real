# So Real v69 scene report — Muse Fringe

Base: `scene_v68.py` copied to `scene_v69.py`; v68 drive pose kept as
`apply_drive_pose_v68()` for diagnosis (`MODE=diag68`). Cafe v68, trio walks
and defaults untouched: Kiriko source outfit, Adri rainbow top/pants +
Hair1, Megami Flora+A2. Trio exact self-collision / sole-lock gates run in
`pose_all` before the Adri entry override (CAMMODE=drive69 applies
`apply_entry_pose(u)` after trio gates, u=t/DUR or U_OVERRIDE).

Added: `ENTRY_KEYS` authored keyframes (45 keys after fix lane; car-local
unscaled; pelvis hip-bone target, phi facing, spine/roll/head/hair tilt,
hair scale hs, hand pitch, ankle/hand targets incl. ('door',pt)
hinge-following and ('wheel',rim_deg) steering-following, door deg, steer
deg, ankle lift, foot pitch, per-key knee-pole kpf/kpz/kpl), smoothstep
interpolation, door hinge rotation (15 parts, hinge local (−0.95,−0.99),
authored full-open 62°), steering rotation about column (7 parts, centre
(0,−0.934,0.654), rim r0.185, hand offset +0.34m rearward), leg/arm
two-bone IK via existing `ccd_arm`, hair follows head exact matrix method
then tilt/scale about head centre, `measure_car_collision()` exact BVH
gate, `measure_overlap_fast()` same exact meshes/pairs minus signed
estimate for dense sampling, `opt69` candidate mode (OPT_JSON
overrides/inserts), `entry_camera()` CAM69 wide/door/seat/hands/feet/head,
modes diag68 / entrycheck (U_LIST samples, CHECK_OUT JSON) / opt69,
STILL_OUT / FRAMES_DIR env. Quality asserts: SAMPLES≥2, ATHR≤0.08,
BOUNCES≥6, OIDN, 1280×720.

Fix lane (Muse Fringe): final keys baked into `scene_v69.py` by
`apply_final_keys.py` from the measured candidate; dense verification
241 samples (step 0.005 + all 60 frame positions) zero BVH pairs on the
baked keys (`collision_v69_dense_final.json`); proof keys zero
(`collision_v69_keyframes.json`). Interpolation absent-field defaults
fixed (hs 1.0, kpf 0.55, kpz −0.16, kpl 0.10; previously 0, knee flip).

Measured anchors (raycast, car-local): seat cushion top z0.237 at (0,−0.50),
backrest/bolster z0.491 at (0,−0.35), seat edge z0.231 at (−0.52,−0.44),
floorboard z0.097 at (0,−1.20), roof underside z1.14 at (0,−0.10). Sill ray
at (−0.92,−0.44) returned 0.93 (hit door/window) — not used as sill height.
Car: centre-drive CarConcept, scale 1.0557, origin world [0.446,−12.159,2.491],
DoorR sidewalk/camera side, pink #86446E. No taller-cabin variant held in
scene assets. Drive-car glass transparent alpha0.14 for proof visibility
(v68 method, labelled).

Defects plain: authored reconstruction (no GTA clip held); door full-open
62° authored (source ratio only); door close is hand-push + oscillation,
not seated handle pull (centre seat, handle unreachable measured); seated
spine recline −54° + roll 7° + hair scale 0.65 forced by 1.14m roof vs
1.76m Adri + long hair, hair hs 0.34–0.54 in aperture reads near-bald in
zooms; hands offset behind rim, not clearly on rim from wide camera; feet
occluded from wide camera; final rendered frame door a few degrees ajar
(closes u1.00 unrendered); 5s timing compressed vs source scale; capsule
clearance not separately measured; Adri entry pose not sole-locked.
Known harmless log noise: barrel/traffic-cone prop import failures, guarded,
pre-existing.

— Muse Fringe
