#!/bin/bash
cd ~/workspace/3d-show-casting/pond-deeper
export ENGINE=CYCLES SAMPLES=2 DENOISE=0 RESX=270 RESY=480 SKIP_EXISTING=1
export CACHE_LOAD=$PWD/work/cloth_cache.npz CACHE_SAVE=$PWD/work/cloth_cache.npz
for attempt in 1 2 3 4 5 6 7 8; do
  echo "ATTEMPT $attempt $(date)" >> work/render.log
  ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python work/cloth_deeper.py -- --render >> work/render.log 2>&1
  n=$(ls frames/f_*.png 2>/dev/null | wc -l); echo "frames=$n" >> work/render.log
  [ "$n" -ge 408 ] && break
  sleep 5
done
echo RENDER_LOOP_DONE >> work/render.log
