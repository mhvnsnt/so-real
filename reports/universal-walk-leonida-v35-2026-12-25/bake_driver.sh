#!/bin/bash
cd ~/workspace/universal-walk-leonida-v35/work
export WORKDIR=~/workspace/universal-walk-leonida-v35/work MEGAMI_GLB=~/workspace/universal-walk-leonida-v35/work/megami-a2only.glb MEG_OUTFIT=a2 MEG_HAIR=flora FPS=12 DUR=5 SAMPLES=2 ATHR=0.08 BOUNCES=6 THREADS=1 TEXCAP=512 GIRL_CAP=768 PROP_CAP=384 PED_CAP=768 TILE=32 ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1 DENOISE=1 RESX=1280 RESY=720 PED_AVOID=1
for w in $(seq 1 720); do AV=$(free -m|awk 'NR==2{print $7}'); NB=$(pgrep -c -x blender||true); [ "$AV" -gt 650 ] && [ "$NB" -eq 0 ] && break; echo "wait avail $AV blender $NB $(date)"; sleep 20; done
echo "bake start avail $AV $(date)"
timeout 7200 ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene.py -- bake > bake35.log 2>&1
echo "bake exit $? $(date)"; grep -E "BAKE|EXACTSELFCOLL|CAPE GRAFT|AssertionError|Traceback" bake35.log | tail -30
