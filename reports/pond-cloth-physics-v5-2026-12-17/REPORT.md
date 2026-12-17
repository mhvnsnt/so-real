# Pond cloth v5 — strain limiting, seam tear points, materials — 2026-12-17

Owner verdict on v4: stretching leaves parts sticking behind, tears holes;
real fabric has tear points; pull in all top-level industry cloth systems
so he stops directing hand fixes. Plus materials library presets.

## Why holes happened (root cause)
1. Scattered HARD PINS (anchors, side straps, whole underbust band):
   pinned vertices stuck behind while neighbours pulled — triangles
   stretched into holes. Game cloth (PhysX/Vellum) uses compliant
   attachments/tethers, not hard pins across garment areas.
2. No strain limiting: edges could stretch 2.6-3x. PhysX cloth stretch
   limits / Vellum strain limiting cap edge strain and distribute excess
   pull to neighbours and seams.
3. Coarse triangles + flat shading read as squares/holes.

## Wired in v5
- **Soft anchor tethers** replace all broad hard pins (only tiny back-tie
  knot clusters stay pinned). Nothing sticks behind.
- **Strain limiting** every substep, before and after grab: fabric edges
  capped at preset stretch_limit (swim 1.35x); excess distributes.
  Panel pull strain p99 1.31-1.44 (v4: 1.73+), max ~2.2 on tiny edges.
- **Tear points = seams only**: fabric edges never break; seam stitches
  break at preset tear_strain (swim 2.2x). This run tear stitches held
  9/9 on hard pull — seam stronger than pull, caption honest.
- **Dense smooth fabric**: render subdivision + smooth shading, no
  squares/triangles. (Sim-density subdivision tested: 17,695 particles,
  unstable/slow on shared CPU — rejected, recorded.)
- **XPBD anisotropic fabric** retained: stiff stretch, soft compression
  (bunch/ball/wrinkle), bend constraints, elastic pre-tension, low
  friction slide, exact body-mesh + SDF + CCD + cloth self-collision
  (3.9M mesh corrections, 189k self pairs this clip).
- **No body-hide deletion**: body whole underneath, clothes cover it.
- **Sewing-pattern structure**: 13 named pattern pieces, 17 seam stitch
  definitions between pieces (Marvelous/CLO panel+seam model).
- **Materials library**: swim/cotton/satin/denim/leather/mesh/latex/
  sticky presets — friction, stretch, compression, bend, pre-tension,
  thickness, stretch limit, seam tear threshold per material.
  See MATERIALS_LIBRARY.md. Sticky = glue/slime consistency, own preset.

## Top-level systems researched / registry
Marvelous Designer + CLO (pattern panels, sewing, thickness/skin offset,
seam rip beta), Houdini Vellum (breakable welds, post-collision passes,
thickness < edge length), Maya nCloth tearable surface, NVIDIA PhysX
cloth (stretch/compression limits, tethers, self/inter collision, 240Hz),
NVIDIA Warp XPBD, Jolt soft bodies, Blender native cloth + Geometry
Nodes XPBD, AC9 Cloth Sim (free pattern drape), Cloth Lab (free),
Simply Cloth Studio (paid, ranked not bought), adaptive anisotropic
remeshing + strain limiting (Narain et al.). Free/open wired here as
solver parameters; paid tools ranked only, none bought.

## Video
pond-cloth-physics-v5.mp4 — 19.3s, 540x960, bob default, captions.
sha256 98cf715450dcebeed09aa2a61b39334afc1ffdba2095670e8fb2ffe30e297b91
Eye-checked contact sheet every beat.

## Defects plain (show, owner decides)
- Panel bottom bunches into a knot after pull/snap; panel does not fully
  snap to rest (mean disp 57mm held).
- Cups elongate pointed on pull-up, small fabric gap spot visible.
- Halter straps fall very long after untie.
- Tear stitches held 9/9 — no seam tear shown this run.
- T-pose, grab ring not hand, low-res upscale render.
- Materials preset renders: denim/latex/sticky panel-pull stills in
  materials/; full preset videos not rendered (shared-CPU time).
