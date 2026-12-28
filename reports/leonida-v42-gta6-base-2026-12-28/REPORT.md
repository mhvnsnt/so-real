# So Real v42 — GTA 6 base correction

Owner: keep Hotel Mar, neon signs, districts, personal stuff
(Club Vixen from Cape Jones); they sit on the GTA 6 map; empty
parts get GTA 6 base reskinned, not flat procedural/floating
buildings. Full audit: GTA6-BASE-AUDIT.md.

## What is true
- The decoded GTA 6 layout (40,750 footprints/heights, roads,
  terrain) is held and Fringe's street already extrudes it —
  we ARE building on the GTA 6 map there.
- GTA 6 meshes/textures/anims: 0/3 legitimately held. Xbox copy
  encrypted with no lawful extractor, Steam has no GTA, 6M is
  leaked files with malware flags. Exact unlocks in audit.
- leonida.npz is still Fringe-local; v42 reads it via GTA6_LAYOUT
  the moment it lands on main.

## Changed
- Deleted our v41 flat filler from the graft (planner continuation
  boxes + horizon ring towers). Replaced with footprint extrusion:
  real layout records when present, flagged standins in proof.
- Every building ground-anchored: plinth skirt ≥1m below grade.
  Gates 8/8 PASS incl. NO_FLOATING + footprint-source metric.
- Reskin districts kept: HOTEL MAR, CLUB VIXEN, CAFE SOL,
  BAR AZUL neon on base buildings.
- Proof eye-checked (960×540 Cycles OIDN): street districts,
  signs readable, oblique shows every building grounded, no
  floating. Honest: proof footprints standin-flagged, facades
  pastel vs Fringe saturated PBR, windows simple recessed glass.

— Muse Cape (v42 lane)
