# So Real v70 Lane A — traffic collision fix — Muse Fringe

Owner rejected v69: cars driving/clipping through hero car, no visible
collision. This lane: diagnosis + standalone patch only. `scene_v69.py`
not edited, no render, no repo landing. District/cafe/trio/hero defaults
preserved (hero car does not move; entry anchors untouched).

## Root cause, plain

The near traffic lane centre was at perp **+3.4** — exactly on the painted
lane-line/parking boundary (dashes at perp −3.4, 0, +3.4; curbs ±5.05).
The CarConcept OBB is **4.600 × 2.880 m** (measured bbox 2.728×4.357,
scale 1.0557, mirrors included; `probe_car.log`), so near traffic spanned
perp 1.96..4.84 while the hero parked car (s=−11, perp 5.2) spans
3.76..6.64: **1.08 m of lateral overlap** whenever their s ranges met.
Open-loop `_car_profile` had no following/yield/collision check at all,
so red and green drove straight through the hero car's side (visible in
v69 contact sheet frames ~26–60). Two more defects found measuring:
the covered parked car was placed **sideways** (length across perp,
into the lane) and the near traffic cone at (−10.5, 4.6) sat **inside
the hero car OBB** for all 60 frames.

## Cars / lanes / timing (v69, street frame s along DIR, perp along PERP)

| car | s0 (root) | lane | speed | perp v69 | perp v70 |
|---|---|---|---|---|---|
| traffic red near | −19 | +1 | 4.1 m/s | +3.4 | **+1.7** |
| traffic blue far | +13 | −1 | 4.4 m/s | −2.6 | **−1.7** |
| traffic green near2 | −36 | +1 | 5.9 m/s | +3.4 | **+1.7** |
| hero pink DRIVE_CAR | −11 parked | — | 0 | +5.2 | +5.2 (unchanged) |
| parked2 yellow | −24 parked | — | 0 | −5.2 | −5.2 (unchanged) |
| covered car | −19 parked | — | 0 | +5.6 sideways | +5.6 parallel |
| cone near | −10.5, perp 4.6 | — | 0 | inside hero | **s=−14.9** |
| cone far / barrier | 5.5/−4.6, −18/−6.4 | — | 0 | clear | unchanged |

OBB centre sits 0.252 m ahead of root (bbox centre offset). Speed profile:
cruise → brake dip to 68% (t 2.2–3.2) → recover (3.8–4.8), 5.0 s, 60 frames.

## Measured before (241 samples: u step 0.005 + all 60 frame positions)

OBB clearance, negative = penetration depth. Full table in
`traffic_collision.json`; worst pairs:

| pair | min clearance | at | overlap frames |
|---|---|---|---|
| red vs covered car | **−1430 mm** | u=0.00 | 1–9 |
| green vs covered car | **−1430 mm** | u=0.51 | 29–45 |
| red vs hero car | **−1080 mm** | u=0.22 | 11–39 |
| green vs hero car | **−1080 mm** | u=0.82 | 47–60 |
| hero car vs cone near | **−1020 mm** | all | 1–60 |
| red vs cone near | −420 mm | u=0.31 | 18–32 |
| green vs cone near | −420 mm | u=0.89 | 54–60 |
| blue vs cone far | +380 mm | u=0.22 | — |
| red vs blue (oncoming) | +3120 mm | u=0.68 | — |
| red vs green (following) | +4322 mm | u=1.00 | — |
| traffic vs trio/peds | ≥ +2384 mm | — | — |

Latent: blue lane geometry overlapped parked2 by 280 mm laterally
(blue never reaches its s in the 5 s window, so no frame showed it).

## Fix (authored controller; source labelled below)

1. **Real lane centres perp ±1.7** (between centreline 0 and dashes ±3.4).
   Hero/parked2 stay in the parking strip beyond the dashes.
2. **IDM car-following + yield/brake controller**, deterministic 60 Hz
   precomputed paths: desired speed keeps the v69 brake dip; same-lane
   leader gap (green now visibly brakes behind red, 5.9→3.9 m/s);
   static-OBB intrusion into the lane corridor triggers lateral steer-clear
   within own half-road, else brake to a stop line. Brake lights driven
   from controller deceleration + profile dip. Same 3 cars, same cruise
   speeds — traffic stays alive, nothing frozen or removed.
3. **Covered car rotated parallel-parked** (`yaw_extra=-pi/2`).
4. **Cone moved** s=−10.5 → −14.9 (gap between covered and hero cars).
5. **Collision volumes + gates**: OBB gate asserted >300 mm on every
   `update_traffic` call (`TRAFFICGATE70` log line); `measure_traffic_bvh()`
   exact evaluated-mesh BVH overlap (traffic vs hero/parked2/covered,
   same method as v69 `measure_car_collision`) for coordinator proof frames.

## Measured after (same 241 samples, controller paths simulated standalone)

| pair | min clearance |
|---|---|
| oncoming red/blue, blue/green | **+520 mm** (worst overall) |
| red/green vs hero car | **+620 mm** |
| traffic vs cones | +1280 mm |
| traffic vs covered car | +1565 mm |
| hero vs cone (moved) | +1672 mm |
| traffic vs trio/peds | ≥ +4035 mm |

Zero overlap samples, zero overlap frames, every pair. Controller check:
241 samples, worst +520.0 mm (red vs blue, u=0.65). End states t=5:
red root s=−0.68 v=3.56, blue s=−6.68 v=3.78, green s=−12.85 v=3.90 —
all still moving, brake dip preserved (red 4.10→2.84→3.56 m/s).

Note: OBB width includes mirrors, so +520/+620 mm is mirror-to-mirror;
body-shell clearance is larger. Suspension roll/pitch (≤0.02 rad) expands
the footprint ~30 mm — inside the 300 mm gate margin. Exact-mesh BVH
zero still needs coordinator confirmation on rendered proof frames
(`measure_traffic_bvh()` provided; not run here, no render in this lane).

## Source labelling

Authored: lane centres, IDM/yield controller, OBB gate, cone move,
covered-car rotation. Source reference only (held registries, nothing
executed/copied): Kronos-True-Traffic yield/lane-change behaviour and
LPDFR/SorryOfficer traffic-law AI entries in `so-real-v66/PULL_REPORT.md`;
GTA6 car colours already wired v66; ped capsule r=0.25 GTA6-wired v66.
No GTA mesh/clip/fragment held or claimed; no decompiled code copied.

## Apply (coordinator)

```bash
cp scene_v69.py scene_v70.py   # coordinator's v70 base, if not already
python3 ~/workspace/so-real-v70-traffic/apply_traffic_patch.py scene_v70.py
```

Applier asserts each anchor exactly once, edits in place: inserts
`traffic_codeblock.py` before `update_traffic`, drives traffic from
controller paths, adds the OBB gate call, rotates covered car, moves
cone, registers `PARKED2_CAR`/`COVERED_CAR_OBJS` for the BVH check.
Verified here: applied to a scratch copy of `scene_v69.py`,
`py_compile` clean with warnings as errors, scratch deleted.
Then in proof: expect `TRAFFIC70 paths precomputed` once and
`TRAFFICGATE70 ... min_obb_clear_mm >= ~490` every frame (520 minus
suspension expansion); call `measure_traffic_bvh()` on entrycheck/proof
frames and expect `overlap_pairs 0` per car. If another lane moves the
hero/parked cars, update `TRAFFIC_STATICS` street coords to match.

Files: `apply_traffic_patch.py`, `traffic_codeblock.py`,
`simulate_traffic.py` (before/after measurement, rerunnable),
`traffic_collision.json` (full pair tables), `sim_output.txt`.

— Muse Fringe
