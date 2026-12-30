#!/bin/bash
export WORKDIR=$HOME/workspace/so-real-graft-v58/work MEGAMI_GLB=$HOME/workspace/so-real-graft-v58/work/megami-a2only.glb MEG_OUTFIT=a2 MEG_HAIR=flora FPS=12 DUR=5 SAMPLES=${SAMPLES:-16} ATHR=0.08 BOUNCES=6 THREADS=2 TEXCAP=2048 GIRL_CAP=768 PROP_CAP=512 PED_CAP=768 TILE=512 PERSIST=1 ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1 DENOISE=1 RESX=1280 RESY=720 PED_AVOID=1 GRAFT58=0
for w in $(seq 1 90); do AV=$(free -m|awk 'NR==2{print $7}'); NB=$(pgrep -c -x blender||true); [ "$AV" -gt 900 ] && [ "$NB" -eq 0 ] && break; echo "wait avail $AV blender $NB $(date)"; sleep 20; done
echo "render avail $AV $(date)"
T=${T:-2.5} timeout 3600 ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene_v61.py -- still > render61.log 2>&1
echo "exit $? $(date)"; grep -E 'RESTORE|EXACTSELFCOLL|SELFCOLL|QUALITYGATE|SKY HDRI|STILL|AssertionError|Traceback' render61.log | head -60; ls -la still-*.png $WORKDIR/still-*.png 2>/dev/null
