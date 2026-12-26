# So Real fast render pipeline v36 — industry, no quality drop
Signed: Muse Fringe. Date: 2026-12-25.
Owner: response took 3 hours, better industry way, wire in repo,
no shortcuts.

## Why 3 hours (measured, plain)
- v35 driver: THREADS=1 (one CPU core), TILE=32, on a VM cell capped
  ~1.5 shared CPUs / 8GB RAM shared with parallel lanes.
- Frame time v35 log: ~58s/frame steady (f42-f60 Saved deltas).
  60f = ~58min pure render; rest was RAM-gate waiting (avail>850MB
  + zero other Blender), OOM kills and full scene rebuilds per retry
  (build+solvers ~115s before first frame, measured).
- Quality was never the bottleneck: SAMPLES=2 already minimal.

## Industry fix wired (all quality-neutral, floor locked v35)
Pipeline pack `pipeline/` + patched scene in this report folder:
1. Threads AUTO (all cores) — was FIXED 1. Blender manual/farm
   standard: auto-detect host cores.
2. Tile 512 (was 32); persistent data on (BVH/textures kept between
   frames); light tree, spatial splits, curves/hair BVH on.
3. One Blender process per contiguous missing range (build amortized),
   resume-by-existing-frame cache, contiguous-range sharding
   SHARD/SHARDS for farm nodes (Kaggle/Oracle/Actions).
4. Preflight QUALITYGATE: samples>=2 ATHR<=0.08 bounces>=6 denoise on
   1280x720+ texcaps at v35 values, fail loud before rendering.
   Cache manifest hashes scene/assets/baked action.
5. Shot-baked path `render_baked.sh`: render baked.blend directly,
   skips scene build + pose/foot/self-collision solvers.
6. Off-VM: `offvm/kaggle_render.py` (Kaggle T4x2 OptiX/CUDA, free
   ~30 GPU-h/wk — GPU Cycles is the 5-50x lever), Oracle ARM 24GB
   (kills OOM waits, no GPU), GitHub Actions shard matrix after
   Jan 1 storage reset. Paid farm only with owner money word.

## Benchmark (this VM, same v35 quality, eye-checked frame)
- Old: ~58s/frame. New scene path f31-33 one process: Saved deltas
  37.7s/frame = 1.54x. 60f estimate ~40min vs ~58min pure + waits.
- Baked path single frame f32: 70s total incl. load vs 149s scene
  path single frame. Baked vs scene f32 mean abs pixel diff 9.1:
  traffic/ped/hair live layers not all keyed in baked.blend — baked
  path is iteration/preview until those keys verified, scene path
  stays final-render authority. Named, not hidden.
- Honest ceiling: VM cell ~1.5 CPU is the wall. Real jump is GPU
  off-VM (Kaggle) or quiet Oracle; no setting fixes shared CPU.
  Samples/bounces/resolution/denoise untouched — no quality drop,
  no grain, no shortcuts (no Eevee swap, no sample cut).

## Use
WORK=<scene work> SCENE=<patched scene.py> FA=1 FB=60 \
  bash pipeline/render_fast.sh
BLEND=<baked.blend> OUT=frames/f_ FA=1 FB=60 bash pipeline/render_baked.sh
Kaggle: upload scene pack dataset, GPU T4x2, run offvm/kaggle_render.py.

Next ranked: 1) Kaggle GPU proof run full60 (owner account ready);
2) key traffic/ped/hair into baked.blend, diff-gate vs scene;
3) Oracle revive for unattended CPU shard; 4) texture .tx cache.
— Muse Fringe
