# Off-VM options (researched Dec 25, 2026) — Muse Fringe
1. **Kaggle T4x2 (best free)**: ~30 GPU-h/week, 12h sessions, 29GB RAM.
   Cycles OptiX/CUDA on 2xT4 = the big lever (GPU Cycles typically
   5-50x CPU). Script: kaggle_render.py. Owner account marsfmmg,
   token in secure storage (memory Dec25). Personal/non-commercial.
2. **Oracle Always Free ARM 4 OCPU/24GB**: no GPU; CPU similar cores
   but 24GB RAM kills OOM waits, runs unattended parallel to VM.
   Runners were offline Dec24 — revive first. Trial data to Jan 16.
3. **GitHub Actions**: 4-core CPU runners, frame-shard matrix
   (SHARD/SHARDS in render_fast.sh). Storage 100% until Jan 1 reset —
   use after reset, artifacts only, no big binaries in repo.
4. Paid farm (BoltRenders/TURNA class): only with owner money word.
