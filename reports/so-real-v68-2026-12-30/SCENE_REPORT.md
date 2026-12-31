# So Real v68 — enterable cafe interior + authored trio drive entry pose — Muse Fringe

Date: 2026-12-31 (America/Chicago). Base: v67 local scene copied to
`~/workspace/so-real-v68/scene_v68.py`, modify-copy only, v67 untouched.
No GitHub landing by this lane (parent lands). No cloned mod code executed.
Nothing here is claimed GTA; temporary CC0 city + held real assets only.

## 1) Enterable interior (built, anchored to building mass)
Cafe volume anchored against the real footprint building (s-5.8..15.2,
p15.8..36.8, h10): ground-floor room s-3..7, facade at p11.0 (0.35m thick
brick piers/sills/header with real window openings), depth to p16.2
overlapping the building mass, side walls, back wall, ceiling slab +
beams, gravel roof slab + fascia. Recessed glass door at p11.85 with jamb
walls, soffit, frame and pull handle; threshold step flush to sidewalk.
Trio sidewalk path (p8.2) passes the entrance. Interior: counter + top,
back-bar shelving, menu board, warm emissive strip, 3 pendant lights
(stem/shade/bulb + warm point lights), real held CC0 assets inside
(outdoor_table_chair_set_01 x2, painted_wooden_bench, planter_box_01).
Extruded CAFE SOL sign mounted on the fascia band. Warm interior reads
through storefront glass in `still-v68-interior.png` (CAMMODE=cafe).
No floating panels: every span is thick geometry tied to floor/walls/roof.

## 2) Trio drive (authored pose, no GTA clip claimed)
CarConcept interior (seats/wheel/pedals/doors, real held model geometry)
was stripped in v67; v68 keeps it, hidden on traffic/parked cars, unhidden
on the parked pink drive car. Full seated-in-cabin pose was tried first
and did not read: the concept cabin is too low, Adri's torso/head sat
above the roofline and the wheel/hands hid behind door/dash. Per task
fallback, final proof is a door-open seated-entry pose beside the car:
driver door swung open on its front hinge (15 real door parts), Adri
seated in the opening torso out, one arm reaching to the wheel, leg down
to the road, in `still-v68-drive.png` (CAMMODE=drive, t=0.5). Authored
pose only, labelled in code/log; no GTA drive clip claimed. Feet-to-pedals
and both-hands-on-wheel are NOT proven; hand-to-target residual in final
entry pose L 154mm / R 266mm (reach limit in entry facing), named plain.

## 3) Gates kept
Trio approved walks unchanged, Megami Flora+A2 locked, Dani/Lilith
background restored (v67), exact self-collision at t=2.5 Kiriko +4.0mm /
Megami -3.8mm contact / Adri +19.1mm, sole-lock clear_after 4.0/4.0/4.0mm,
PEDAVOID-GATE min clearance 120.9mm, QUALITYGATE pass on every still
(1280x720, SAMPLES4, ATHR0.08, BOUNCES6, OIDN on, girl_cap768,
prop_cap512, ped_cap768). Eye-checked all three stills, no grain:
interior wide, drive close, trio front (`still-v68-front.png`, cafe
window at left edge, GTA-colour cars right).
Memory note plain: TEXCAP1024 for final stills (v67 used 2048) after two
OOM kills at TEXCAP2048 under parallel-lane RAM pressure; still above the
QUALITYGATE floor. THREADS1/TILE256/PERSIST0 for the same reason.
Full60 NOT rendered this lane: RAM/time (each still ~4min build+render,
two OOM kills, service restart mid-drive); owed, run SAMPLES2 like v67
when RAM is free. Frames dir sweep n/a (no anim frames produced).

## Defects plain
- Drive is entry pose, not seated driving; hand not on wheel rim, pedals
  not proven, legs partly hidden by door/fender.
- Cafe brick texture streaks vertically on piers; awning reads mostly as
  fascia + support rods, awning slab barely visible; side wall plain.
- Interior furniture sparse (2 table sets + bench); counter/shelves are
  textured mass, not detailed cafe equipment.
- Slab background buildings remain; Dani background gait still reads
  run-like at some phases (v67 retarget, unchanged).
- SAMPLES4 stills only, no SAMPLES32/Kaggle, no full60 this lane.
- Barrel/cone props missing guarded (v67, unchanged); readable GTA
  install 0 held; interiors/living/clothing catalog from v67 carried
  (`interiors_living_clothing.json`), cafe is first built room from it.

Ranked next: 1) full60 SAMPLES2 with cafe in frame + drive enter/seat/
steer/exit sequence on a taller-cabin car; 2) wardrobe 43-slot UI on trio
secondary outfits; 3) second enterable interior (club) + interior camera;
4) club dance full60 segment; 5) Kaggle SAMPLES32/24-30fps.

— Muse Fringe
