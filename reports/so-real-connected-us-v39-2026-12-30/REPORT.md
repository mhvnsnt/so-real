# So Real v39 — Connected US + TopologyAI NeDO/MetaCloth — Muse Fringe

Owner Dec 30: Reddit r/TopologyAI link into repo/game, prove it, GTA V base +
GTA VI on top, connected United States CA→FL real scale, animations/scene,
converge with Muse Cape quality (reflections/ground everywhere).

## Lanes (no duplicate)
- Cape: quality graft + continent + animation inventory/build.
- Fringe (this pack): TopologyAI character/garment — NeDO/MetaCloth two-way
  cloth/soft-body, mesh topology audit gate, scale numbers handoff, quality
  convergence preset inventory.

## Source post (exact)
"Soft Body and Cloth Physics Are Basically Solved in Unreal Engine 5 with
GPT-6.3 Astra", r/TopologyAI, u/Miserable_Peak_7649, Dec 29 2026.
NeDO GPU cloth + reduced-order FEM soft tissue CPU, fabric forces fed back
into body. Reported two-way: −8.7% vertical, −5.4% side, −1.9% front-back
movement; neckline sides follow body, center drapes free; OFFLINE 120 Hz;
median gaps sides 2.36mm / center 16.17mm. Paper: arXiv:2612.31513
"Neural Deformable Optimizer" (Ngo & Chen, Dec 30 2026 per post link).
UE 5.8 note: Epic forum says unified Chaos Flesh/Cloth solver did NOT ship
in 5.8 — MetaCloth two-way is a custom coupling, which is what we wire.

## Pulled in
- NeDO source: github.com/zhojyu/nedo @ b857e453, Apache-2.0, checkpoints
  2026-12-05/08/28.pt (452KB each) in nedo-src/. 113,574-param learned
  iterative solver, implicit-Euler incremental potential as loss,
  Divide-and-Truncate penetration-free, zero intersections reported,
  two-layer outfit 65fps@5iter / 28fps@20iter (authors, RTX-class GPU).
- VM has no CUDA/torch: full NeDO inference = Kaggle GPU route (v36/v37
  pipeline). Not claimed run here.

## Proven here (VM, reduced model)
twoway_cloth_softbody.py @120Hz: one-way tissue RMS 14.16mm peak 26.09mm;
two-way RMS 12.87mm peak 25.49mm = **−9.1% RMS movement**, penetration after
truncation 0mm. Same direction/size as post's −8.7% vertical. Reduced
1-DOF proof of coupling math + gate, not full NeDO garment sim — labelled.

## Topology audit gate (held trio)
mesh_audit.py PASS: Kiriko 261,842v/365,505t/870 joints/9,005 morph targets,
Adri 22,852v/40,674t/727j/3 anims, Megami A2 + Adri hair1 skinned+UV.
Rules wired: deforming = deliberate joint edge flow + pose test; static =
decimate+bake; garment = single-skeleton conform + 2–6mm clearance (v38).

## Connected US scale (handoff to Cape continent)
LA↔Miami 2,335.6 mi / 3,758.8 km straight; LA offset from Miami
−2,279.0 mi east, +572.8 mi north. 1 unit=1m, float64 world / float32
cell-local, 512m streaming cells, origin rebase 2048m, HLOD→LOD2.
Middle reserved I-10 corridor, not filled. Drive 70mph = 33.4h literal;
show cuts use flight/fast-travel/time-scale. GTA V = CA base (lawful
own-copy only, no readable install in hand), GTA VI = FL top layer
(own-copy pipeline ready, 0 RAGE/meshes/clips held, no pirated/leaked).

## Quality convergence
quality_convergence.json locks district preset everywhere: HDRI 1.05,
glossy bounces 6, OIDN, wet gutter coat 0.6/rough-scale 0.38, asphalt
coat 0.12, clearcoat cars, glass rough 0.07, tex city512/girl768, CRF16.
v38 picture lacked it because it was a board/diagram, not a scene render —
boards now labelled board, scene proof renders at preset or higher.

## Owed plain
Kaggle NeDO garment inference on Kiriko/Megami secondary top/bra; Cape
continent/animation graft render at preset; Dani/Lilith; 24–30fps/1440p;
GTA own-copy readable install. No scene video in this pack (Cape lane).

— Muse Fringe

## Audit addendum (audit-cape-quality.md)
Root cause measured: combined_graft.build() never called in v35/v37;
wet asphalt dialled down v17 (rough_scale .52→.85, coat .40→.12);
2K HDRI texcapped 512²; drivers SAMPLES2/TEX512 vs Cape district
SAMPLES32/TEX2048; QUALITYGATE still v20 floor; comment-swallowed
caustics/transparent/PERSIST. Checklist exact values in audit file
for Cape lane. Scale research: playable compressed continent 1:200
(18.8km LA-Miami) or 1:250; literal coords kept in scale file.
