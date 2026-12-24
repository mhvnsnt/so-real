#!/bin/bash
# v24 ALL UPGRADES merged, no regress: v20 foot planting/IK/ground sensing +
# v18/v19 feminine arms on default-draft walks + v21 approved relaxed idle +
# v22 QUALITYGATE above v20 floor + v23 Dani full-mesh fix.
# Above floor: 1280x720 SAMPLES=2 ATHR=0.10 BOUNCES=4 OIDN ON
# TEXCAP=512 GIRL_CAP=768 PROP_CAP=384 PED_CAP=768. Cut chunk, never quality.
cd ~/workspace/universal-walk-leonida-v24/work
mkdir -p frames
export FPS=12 DUR=5 SAMPLES=2 ATHR=0.10 BOUNCES=4 THREADS=2 TEXCAP=512 GIRL_CAP=768 PROP_CAP=384 PED_CAP=768 TILE=32 PERSIST=1 ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1 DENOISE=1 RESX=1280 RESY=720
for try in $(seq 1 120); do
  A=1
  while [ -f "$(printf 'frames/f_%04d.png' $A)" ] && [ $A -le 60 ]; do A=$((A+1)); done
  if [ $A -gt 60 ]; then echo "ALL 60 FRAMES DONE"; break; fi
  B=$((A+2)); if [ $B -gt 60 ]; then B=60; fi
  for w in $(seq 1 720); do
    AV=$(free -m | awk 'NR==2{print $7}')
    NB=$(pgrep -c -x blender || true)
    if [ "$AV" -gt 2200 ] && [ "$NB" -eq 0 ]; then break; fi
    echo "wait mem avail ${AV}MB blender ${NB} frame $A try $try $(date)"; sleep 10
  done
  echo "resume $A-$B try $try avail ${AV}MB $(date)"
  FRAME_A=$A FRAME_B=$B ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene.py -- anim >> anim.log 2>&1
  echo "exit $? frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
  sleep 5
done
echo "DRIVER DONE frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
grep -E "QUALITYGATE|FOOTIK-REPORT|GAITMEASURE|SELFCOLL-GATE" anim.log | tail -8
