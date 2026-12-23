# Universal Walk Leonida v19 - Adri arm fix, texture raise, Dani Walk_Loop

Date: 2026-12-23. Owner: keep upgrading everything; likes walks, arms
needed more feminine (v18 arm layer); default draft walks saved never
edited, ARM_LAYER=0 = v17.
Cut: universal-walk-leonida-v19-chunk22.mp4, CHUNK 22 of 60 frames
(NOT full cut), native 1280x720, 12fps, 1.83s, idle to walk.
sha256 866733bbe9e73b56fa4b674a8c93c474e902b45b554c4ac5a03ad46c2faf5c4e.
Render could not finish in session: parallel-lane memory pressure
(available RAM sustained 250-900MB for ~1h, repeated OOM/abort kills
at chunk first frames) stopped progress at frame 22 after ~3.5h.
Resumable: work/render_driver.sh (memory-wait, resumes first missing
frame 23, TEXCAP384 city/GIRL512) + work/frames/f_0001-0022.png kept
locally for resume, NOT swept. Full 60f owed in quiet window; chunk
never presented as full.
Contact sheet frames 1/10/20/22 eye-checked: feminine idle stance,
blend, walk arms counter-swinging opposite legs with soft elbows and
Adri arms clearing hips; feet planted contact shadows; Adri hair
seated; Kiriko source outfit/tattoos; cars visible every panel,
Dani + Lilith pedestrians behind, tree, cloudy HDRI sky.

## 1. Adri arm swing fixed (root cause measured)
v18 in-scene Adri arm_swing 344mm vs FK ~455mm, Kiriko 464mm.
Two defects found by CALIB measure mode:
- Adri carry-out Z signs were REVERSED for her rig: CALIB +0.25rad Z on
  DEF-upper_arm.L moved hand lat -46mm (outward, handL lat<0) and on
  DEF-upper_arm.R lat -48mm (inward, handR lat>0), so v18 outL=-1/outR=+1
  pushed hands INTO hips; self-collision push fought it and ate swing.
  Fixed outL=+1/outR=-1 (Kiriko signs unchanged, hers measured correct).
- .001 segment share applied 0.0 rotation (no-op). Now seg_share=0.50 of
  swing/elbow delta shared across DEF-upper_arm/forearm .001 segments.
- back_limit=0.70: back-swing limited (hand brushes hip; full symmetric
  swing at higher dials penetrated self-collision -41mm measured),
  forward swing full.
Final Adri dials: swing_add 0.08, elbow_base 0.13, elbow_pulse 0.15,
carry_out 0.10, wrist_soft 0.12, clav 0.05, asym 0.12, lag 0.55.
Measure mode GAITMEASURE cruise: Adri arm_swing 475mm (target >=420),
Kiriko 460mm, cadence Adri 103spm / Kiriko 111spm unchanged, foot swing
571/761mm, hip sway 67/84mm. Self-collision min +2.1mm Adri / +2.4mm
Kiriko measure, positive, no pose lift. Intermediate dials measured:
378mm (share only), 517mm (sign fix + high dials, overshoot, dialed down).

## 2. Texture quality raised
v18 TEXCAP=320/GIRL_CAP=256. v19 GIRL_CAP=512 all frames; city TEXCAP
640 frames 1-15, 512 frames 16-22, 384 set for frames 23-60 (repeated render
OOM kills under parallel-lane memory pressure forced the step-down;
named defect, not faked). PROP/PED caps 384 then 256. TEXCAP now
applies to city images only (snapshot before girl import), girls keep
512. Memory-wait resumable chunk driver (render_driver.sh), frames
resumed from first missing, chunk never presented as full.

## 3. Dani pedestrian real Walk clip
Held dani_anim.glb copies checked: xxxsl-real-walks = Jog_Fwd_Loop only
(v18 jog defect), xxxsl-walk-variety = CMU137_04_LadyWalk,
xxxsl-clothing-quality + xxxsl-fitting-measured = Idle_Loop/Walk_Loop.
v19 uses xxxsl-clothing-quality Dani Walk_Loop (16f, bones_curved 69),
root speed 1.30 -> 1.15 m/s walk pace. Ped clip selection now prefers
Walk over Jog always. Lilith Walk_Loop kept.

## Gates
Floor sole +4.0mm drawn surface both girls every logged frame; hair
gate 0.0mm; self-collision positive no pose lift; facing==velocity
(dot=1.0); camera front hemisphere assert; idle frame1 stance;
smootherstep walk envelope (v11). Cars visible checked frames,
sky HDRI, buildings/ground PBR, props, pedestrians kept, nothing
removed/regressed from v18. Default draft walks untouched (copied,
never edited); ARM_LAYER=0 reproduces v17.

## Honest material state / defects
Temporary city Poly Haven CC0 + Khronos CarConcept on real Leonida
layout, never claimed GTA/Steam. No pirated/leaked GTA archives.
Steam no-QR approve tap still owed by owner; no Steam material claimed.
Defects: city texture cap stepped 640->512->384 across chunks under
OOM pressure (girls 512 throughout, still above v18 320/256); 12fps;
no voice; Lilith pedestrian low detail/decimated; background buildings
slab+window shader at distance; render repeatedly OOM-killed by
parallel lanes, driver resumed frame-by-frame.

## Ranked next
1. Owner verdict on Adri arm swing / feminine dials per girl.
2. Finish frames 23-60 via resumable driver in quiet window, then
   re-render uniform TEXCAP 640-768 if window allows.
3. CMU 137_38/24 via legitimate route, retarget arm/upper partials.
4. Steam no-QR approve + owned extraction; GTA own-copy export when
   readable folder held.
5. Pond/Megami/Eirie on locked standard, same dials fitted per body.
