# So Real / Pond cloth, models, physics — industry audit 2026-12-17

Owner: improve everything a lot, figure where we are vs top industry
standard, pull multiple levels of top systems in, stop hand-tooling and
stop making him name every cloth defect.

## Where we actually are (measured, Pond v4)
- Shell-fit garments on her own surface, exact weights + 66 morphs, bob
  default, 18-set bikini library, any color/pattern/material, portable cuts.
- Custom C PBD cloth: 9,474 particles, edge+bend+stitch constraints,
  graph-colored Gauss-Seidel, 240Hz substeps, exact body-mesh collision
  (36,958 tris), cloth self-collision, speculative CCD, SDF broad phase,
  low-friction slide, fabric presets incl. sticky as separate material.
- Godot side held: Jolt rigid/ragdoll, SpringBoneSimulator3D hair/cloth
  chains, collision rig, self-collision, XPBD active ragdoll (M-Endorphin),
  liquid-on-skin v2. Blender stack registry landed (MPFB2, BlenRig, VRM,
  TexTools, Rigify, DAZ bridge).
- Defects owner caught that metrics missed: hardened shell (shape keys),
  glue/slime peel (rest hug+friction), floating straps, and now v4:
  stretch leaves parts sticking behind, tears holes, no real tear points.
  Root cause: edge-only PBD. No strain limiting, no triangle
  area/shear (continuum) constraint, no long-range attachments, tear
  only on 9 seam stitches with a distance threshold.

## Top industry stack, multiple levels
### Level 1 — garment authoring (pattern-first, not shell-first)
Marvelous Designer / CLO: 2D sewing patterns, seam sewing, fabric
library with measured stretch/shear/bend/thickness, grading, drape.
Free/open route: Garment Tool + Cloth Lab (GPL, patterns/extraction/
sewing/tearing) and AC9 Cloth Sim (free, DXF-AAMA/CLO pattern import,
Newton solver) inside Blender; Simply Cloth Studio 2 paid ~$36.
Gap: our cuts are shell regions, no 2D pattern, no seam allowance,
no grain direction -> anisotropy cannot be authored properly.

### Level 2 — solver (continuum, not edge springs)
Film/fashion: Baraff-Witkin continuum FEM, anisotropic stretch/shear,
strain limiting (Narain 2012), adaptive anisotropic remeshing.
Research top: IPC / Codim-IPC / libuipc (Apache-2.0, GPU, Baraff-Witkin
cloth + shell bending + intersection-free contact, sewing patterns),
NVIDIA Newton/NeDO, VBD/AVBD. Games: Unreal Chaos Cloth (XPBD,
stretch/shear/bend, LRA, self-collision, skinning backstops), Jolt
soft bodies (XPBD edge/bend/volume/LRA/skinned, CCD).
Gap: ours is edge+bend PBD only. No continuum strain, no remeshing,
no intersection-free contact guarantee, CPU only.

### Level 3 — collision/contact
IPC barrier + CCD line search = provably intersection-free; Chaos/Jolt
vertex-triangle + edge-edge self-collision with friction. Ours:
point-triangle body + particle self-collision + speculative CCD.
Missing edge-edge, continuous self-collision, two-way body coupling
(cloth pushes flesh; jiggle currently visual only, collision mesh is
rest body).

### Level 4 — tearing/fracture
Real fabric tears at seams/stitch lines and along grain, with fray.
Industry: seam stitch break thresholds (ours, partial), dynamic
tearing with remeshing at tear front (Cloth Lab 5.2 XPBD tearing,
Houdini Vellum tear), strain-based element splitting.
Gap: fabric itself cannot tear; holes are solver failure, not tearing.

### Level 5 — runtime/game integration
WWE 2K/GTA: skinned shell + morphs for tight pieces (we match this),
bone-chain cloth for loose, cloth sim only hero pieces, body-hide
(owner ruled: NO hide/delete skin under clothes — keep body whole,
collision instead), per-piece material/color creator slots (held).
Godot: Jolt soft bodies exist but not exposed; need GDExtension or
XPBD addon to run this cloth in-engine instead of Blender bake.
Gap: Pond cloth proof is Blender-side only, T-pose, grab ring.

### Level 6 — body/soft tissue
FEM soft body (libuipc SNK), muscle/fat presets per girl, local indent
squish. Ours: oscillator jiggle + morph dial. Gap named in Dec 15 audit.

## Ranked gaps (impact first)
1. **Strain limiting + triangle area/shear + LRA** — fixes holes,
   sticking-behind slivers, rubber elongation. IMPLEMENTED v6 (below).
2. Pattern/sewing authoring (Cloth Lab/Garment Tool/AC9 in Blender) —
   grain, seams, real tear points, measured fabric presets.
3. Dense stitch-scale garment mesh + subdivision/remesh so fabric
   reads smooth, not triangles (owner cloth-realism law).
4. Edge-edge self-collision + two-way flesh coupling; collision mesh
   follows jiggle/morphs/animation, not rest body.
5. Godot runtime cloth (Jolt soft-body GDExtension / XPBD addon),
   animated body, hand grab, not T-pose bake.
6. libuipc/IPC offline hero solver for close-ups (GPU needed; check
   CUDA availability before promising).
7. Measured fabric library (stretch/shear/bend/friction/thickness
   per material) replacing hand-tuned presets.
8. Soft-body flesh FEM / per-girl mass presets.

## Implemented this pass (v6, on v4 base)
- Strain limiting: hard edge-strain cap 1.38, Gauss-Seidel projection,
  only seam stitches may exceed and tear (authored tear points).
- Triangle area constraint on all garment triangles (continuum
  shear/area coherence, min 0.45 / max 1.85 rest area).
- Long-range attachments: geodesic distance to nearest anchor along
  constraint graph, travel cap geodesic x1.45 + 20mm (Chaos/Jolt method).
- Same beats/camera/bob as v4 for direct comparison; strain metrics
  printed per beat vs v4 (p99 ~2.5-3.0 at pulls in v3/v4 reports).
