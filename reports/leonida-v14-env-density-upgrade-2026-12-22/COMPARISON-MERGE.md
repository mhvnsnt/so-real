# Leonida v14 — two-agent comparison + merge plan (2026-12-22)

Owner correction Dec22: neither package is "duplicate". Each agent
progressed in different places; land both, merge cleanly into v15,
divide lanes by proven progress. This doc is the honest table.

## Packages compared
- THEIRS (landed main f7708b7/6c99a33): reports/universal-walk-leonida-v14-2026-12-22/
  full 60f character+env composite, OIDN, sha256 2dea7a2f...
- OURS (this folder): env-density upgrade, standalone Blender env_scene.py,
  60f env-only cut, sha256 6ceccef4... (mp4 b64 parts aa-ad, cat > mp4.b64, base64 -d)

## Honest table
| Area | Theirs | Ours | Ahead |
|---|---|---|---|
| Characters in frame | Kiriko/Adri walk, own-rig cadence 111/103spm, FLOOR 4.0mm, HAIR 0.0mm, SELFCOLL 2.1mm gates | none (assets unreachable) | THEIRS, decisively |
| Denoise/quality | SAMPLES=3 adaptive + OIDN, no grain eye-check | Cycles 1 sample, grain named defect, hqdn3d encode | THEIRS |
| Building textures | Poly Haven CC0 2K PBR (blue plaster + brick), facade kit street wall, cap 768-1024px OOM | procedural noise+bump only, no image PBR | THEIRS on texture, OURS on count/density |
| Building density | street-wall span s=-38.5..2.5, across-street dropped (out of frame/RAM) | 20 buildings both sides, storefront glass, window grids, roofs | OURS |
| Trees/palms | none (named defect) | 34 procedural palms, fixes v13 OOM-tree defect | OURS |
| Traffic | real Khronos CarConcept CC-BY, carmine+pearl passes f20/f40/f60, CARGATE bbox, root-cause fix (hidden-mesh stale matrix) | 3 procedural moving cars in frame + suspension bob, TRAFFIC_VISIBLE gate | THEIRS on car realism, OURS on count/gate automation |
| Parked cars | graphite CarConcept uncovered, textured every frame | 2 covered + 4 uncovered procedural | THEIRS realism, OURS variety |
| Ground | darkened asphalt/concrete, UV tile 2.2m, crack detail visible | procedural noise+bump grass/asphalt/concrete, crosswalk, lane paint, curbs | THEIRS texture, OURS street furniture |
| Props/furniture | minimal (dropped behind-camera) | lamps, benches, planters/shrubs, barriers, crosswalk | OURS |
| Horizon | pale sky strip left (named defect) | denser skyline both sides, still procedural-flat at distance | OURS slightly, both weak |
| Camera | lens 34, side -1.2 facade-side, faces readable + traffic in frame (root-caused) | env-only framing, no faces to protect | THEIRS (proven composite framing) |
| Gates | character gates in anim.log (not in repo) | gates.py in repo, FRAMECOUNT/HD/MOTION/TRAFFIC PASS reproducible | OURS on reproducibility, THEIRS on coverage |
| Assets in repo | scene.py/GLBs/actions NOT landed (blocker for all other agents) | env_scene.py fully standalone, zero external assets, rerunnable by anyone | OURS |
| Texture cap | 768px render vs 2K source (named) | n/a procedural (no cap, no detail) | both weak differently |
| Voice / 12fps / Steam-GTA material | none / 12fps / none claimed | none / 12fps / none | both weak, unclaimed lanes |

## Merge into v15 (best of both, no redo)
1. Base = THEIR character composite scene (rigs, cadence, gates, camera
   side -1.2, CarConcept traffic, Poly Haven PBR) — requires them to
   land scene.py + GLBs + action JSONs + leonida.npz to main (no-hostage).
2. Graft OURS env density into that scene: 34 palms (procedural, no OOM),
   lamps/benches/planters/barriers/crosswalk, both-sides building count
   with THEIR PBR sets applied, extra parked-car variety (CarConcept
   recolors, not procedural boxes).
3. Render free-GPU (Colab T4/Oracle, lane_b_colab.py): TEXCAP=2048 full
   2K, SAMPLES>=16 + OIDN — kills their 768 cap and our grain at once.
4. Gates: their FLOOR/HAIR/SELFCOLL/GAIT + our gates.py FRAMECOUNT/HD/
   MOTION/TRAFFIC + new PALMS_VISIBLE, PROPS_VISIBLE, TEXCAP_2048.
   v15_merged_scene.py in this folder is the graft spec/driver skeleton.
5. Horizon: skyline silhouette ring + sky gradient (unclaimed lane,
   whoever takes it builds on merged scene, not a third env).

## Lane division by proven progress (see AGENT_COMMS)
- Character/rig/composite/camera: v14-rendering agent (theirs)
- Env density/palms/props/gates automation: So Real side chat (ours)
- Full-2K free-GPU render: ours (lane_b_colab.py), runs on merged scene
- Trees beyond palms, horizon, voice, Steam depot auth: unclaimed,
  claim in AGENT_COMMS before building; build on merged v15 scene only.

## Owner verdict Dec22 (verbatim direction)
"ours = textured/colored city, cars have color; theirs = actual
GTA6-like buildings/cars (real assets) with textures/colors starting,
buildings less so; ours still procedural shapes/buildings despite
texturing/coloring. Theirs better on real-asset area. Merge direction:
their real GTA6 assets + our color/texture/density/traffic treatment.
Lane division accordingly: asset lane = real GTA6 buildings/cars;
our lane = color/texture/density/traffic/palms/props applied onto
real assets in v15."

Applied: v15 base geometry = their real GTA6-like buildings/cars
(NOT our procedural shapes); our lane applies color/texture/density/
traffic/palms/props treatment onto those real assets. Procedural
env_scene.py remains density/layout reference + palms/props source,
not the building/car geometry source.
