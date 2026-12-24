#!/bin/bash
# v21 relaxed idle arms: full 60f native 1280x720 12fps, resumable, memory-wait, no approval cards.
cd ~/workspace/universal-walk-leonida-v21/work
mkdir -p frames
export FPS=12 DUR=5 SAMPLES=1 ATHR=0.25 BOUNCES=1 THREADS=4 TEXCAP=256 GIRL_CAP=512 PROP_CAP=192 PED_CAP=192 TILE=16 PERSIST=1 ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1 DENOISE=0
for try in $(seq 1 80); do
  A=1
  while [ -f "$(printf 'frames/f_%04d.png' $A)" ] && [ $A -le 60 ]; do A=$((A+1)); done
  if [ $A -gt 60 ]; then echo "ALL 60 FRAMES DONE"; break; fi
  B=$((A+5)); if [ $B -gt 60 ]; then B=60; fi
  for w in $(seq 1 180); do
    AV=$(free -m | awk 'NR==2{print $7}')
    if [ "$AV" -gt 700 ]; then break; fi
    echo "wait mem avail ${AV}MB frame $A try $try $(date)"; sleep 20
  done
  echo "resume $A-$B try $try avail ${AV}MB $(date)"
  FRAME_A=$A FRAME_B=$B ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene.py -- anim >> anim.log 2>&1
  echo "exit $? frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
  sleep 5
done
echo "DRIVER DONE frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
grep -E "FOOTIK-REPORT|GAITMEASURE|SELFCOLL-GATE" anim.log | tail -8
