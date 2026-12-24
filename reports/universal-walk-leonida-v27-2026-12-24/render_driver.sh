#!/bin/bash
# v27 Megami hair Adri-v5: exclusive afro switch + reseat + sheen in trio,
# frames 10-21 (idle->blend->walk, same as v26 for A/B). Above v20 floor:
# 1280x720 SAMPLES=2 ATHR=0.08 BOUNCES=4 OIDN TEXCAP=512 GIRL=768.
# Cut chunk, never quality. - Muse Fringe
cd ~/workspace/universal-walk-leonida-v27/work
mkdir -p frames
export MEGAMI_GLB=~/workspace/universal-walk-leonida-v27/work/megami-nomorph.glb MEG_HAIR=afro FPS=12 DUR=5 SAMPLES=2 ATHR=0.08 BOUNCES=4 THREADS=1 TEXCAP=512 GIRL_CAP=768 PROP_CAP=384 PED_CAP=768 TILE=32 PERSIST=1 ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1 DENOISE=1 RESX=1280 RESY=720 PED_AVOID=1
for try in $(seq 1 60); do
  A=10
  while [ -f "$(printf 'frames/f_%04d.png' $A)" ] && [ $A -le 21 ]; do A=$((A+1)); done
  if [ $A -gt 21 ]; then echo "ALL PROOF FRAMES DONE"; break; fi
  B=$((A+2)); if [ $B -gt 21 ]; then B=21; fi
  for w in $(seq 1 720); do
    AV=$(free -m | awk 'NR==2{print $7}'); NB=$(pgrep -c -x blender || true)
    if [ "$AV" -gt 1400 ] && [ "$NB" -eq 0 ]; then break; fi
    echo "wait avail ${AV}MB blender ${NB} frame $A try $try $(date)"; sleep 15
  done
  echo "resume $A-$B try $try avail ${AV}MB $(date)"
  FRAME_A=$A FRAME_B=$B timeout 2400 ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene.py -- anim >> anim.log 2>&1
  echo "exit $? frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
  sleep 5
done
echo "DRIVER DONE frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
grep -E "QUALITYGATE|MEGAMI HAIR|PEDAVOID-GATE|FOOTIK-REPORT|GAITMEASURE" anim.log | tail -12
