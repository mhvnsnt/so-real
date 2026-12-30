#!/bin/bash
cd ~/workspace/so-real-v65
export WORKDIR=$HOME/workspace/so-real-graft-v58/work MEGAMI_GLB=$HOME/workspace/so-real-graft-v58/work/megami-a2only.glb MEG_OUTFIT=a2 MEG_HAIR=flora FPS=12 DUR=5 SAMPLES=${SAMPLES:-8} ATHR=0.08 BOUNCES=6 THREADS=2 TEXCAP=${TEXCAP:-2048} GIRL_CAP=768 PROP_CAP=512 PED_CAP=768 TILE=512 PERSIST=1 ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1 DENOISE=1 RESX=1280 RESY=720 PED_AVOID=1 GRAFT58=0 T=2.5
mkdir -p angles
for m in aerial reverse; do
  echo "=== $m $(date) ==="
  CAMMODE=$m timeout 2400 ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene_v65.py -- still > render65-$m.log 2>&1
  echo "$m exit $?"
  cp $WORKDIR/still-2.5.png angles/still-v65-$m.png && echo saved
  grep -E 'PANELFIX|CAMMODE|QUALITYGATE|Traceback' render65-$m.log | head -12
done
