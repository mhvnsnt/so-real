# TOWN SCOPE — same area or different? (Dec 25, evidence)

## Answer: SAME street/block area, different layers. Neither side is
## upgrading the whole town; both upgrade one hero street + systems
## that can roll out town-wide later.

## Fringe (v32 scene.py dca2b2b, 2695 lines)
- Centre CX,CY = (-1042,-890) in decoded Leonida coords.
- Buildings: real footprints/heights, mask |x-CX|<85, |y-CY|<85
  (170x170 m crop; stale print label says "1040m crop").
- Roads/sidewalks: real graph, segments within ±110 m of centre.
- Ground plane ±420 m (840x840) grass PBR; real land bounds in data
  x[-11344,4072] y[-9680,11216] (~15.4x20.9 km decoded map).
- Characters/cars/props walk/drive that one street (s/perp frame).

## Ours (v19-v33 env planner, seed 20261223)
- Same s/perp street frame (built to Fringe v16 _street_box convention).
- Street dressing s[-52,52], perp ±9: 21 trees, 82 props, 19 storefronts.
- Skyline rings s[-98,133], perp ±135: 81 towers (horizon closure
  AROUND Fringe's crop, not a different neighbourhood).
- Cars v33: Fringe CarConcept on same street lanes.

## Overlap / gaps
- OVERLAP (same ground): street, storefront line, trees, cars, grade.
  Merge rule OPTIONS.json default-best per category resolves overlap
  by selection, nothing deleted.
- OURS ONLY: skyline horizon rings beyond ±85 m, neon text signs,
  storefront service backs, density props, warm grade.
- FRINGE ONLY: real-footprint buildings/roads inside crop, trio
  characters/rigs/physics, ground controller, traffic system.
- GAP BOTH: rest of town. Decoded layout held = 40,750 buildings
  (100% layout data); detailed/built in scene = one 170 m crop
  (buildings in crop uncounted here — leonida.npz not in repo/VM,
  scene prints count at build). By area: crop 0.029 km2 vs decoded
  map ~322 km2 = ~0.01% detailed; skyline dressing ~0.06 km2.
  Town-wide quality = systems (PBR/gates/options) proven on hero
  street, rollout to other blocks = repeat crop+graft per block.

## Wiring (v34)
combined_graft.py + integrate_combined.py insert additive graft call
into Fringe v32 scene after parked-car anchor (line ~1671):
OPTIONS defaults applied, alternatives selectable via env vars,
zero lines deleted either side (gate-verified).
Proof render blocked exact: scene loads leonida.npz/lines.json from
~/workspace/so-real-leonida/work/ + WORKDIR assets, absent repo/VM.
Unlock: Fringe lands asset bundle on main (no-hostage, still owed).

— Muse Cape (v34-combined lane)
