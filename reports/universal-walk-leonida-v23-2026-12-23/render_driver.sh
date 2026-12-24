#!/bin/bash
# v23 Dani fix proof f37-60, quality above v20 floor: 1280x720, samples12 adaptive, OIDN denoise, tex512/girl768/ped768. No grain settings.
cd ~/workspace/universal-walk-leonida-v23/work
mkdir -p frames
export FPS=12 DUR=5 SAMPLES=12 ATHR=0.05 BOUNCES=4 THREADS=2 TEXCAP=512 GIRL_CAP=768 PROP_CAP=384 PED_CAP=768 TILE=32 PERSIST=1 ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1 DENOISE=1 RESX=1280 RESY=720
for try in $(seq 1 60); do
  A=37
  while [ -f "$(printf 'frames/f_%04d.png' $A)" ] && [ $A -le 60 ]; do A=$((A+1)); done
  if [ $A -gt 60 ]; then echo "ALL PROOF FRAMES DONE"; break; fi
  B=$((A+3)); if [ $B -gt 60 ]; then B=60; fi
  for w in $(seq 1 1440); do
    AV=$(free -m | awk 'NR==2{print $7}')
    NB=$(pgrep -c -x blender || true); if [ "$AV" -gt 1500 ] && [ "$NB" -eq 0 ]; then break; fi
    echo "wait mem avail ${AV}MB frame $A try $try $(date)"; sleep 5
  done
  echo "resume $A-$B try $try avail ${AV}MB $(date)"
  FRAME_A=$A FRAME_B=$B ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene.py -- anim >> anim.log 2>&1
  echo "exit $? frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
  sleep 5
done
echo "DRIVER DONE frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
grep -E "PED Dani|PED gear|FOOTIK-REPORT|GAITMEASURE" anim.log | tail -8
