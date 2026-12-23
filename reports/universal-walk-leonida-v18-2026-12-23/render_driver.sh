#!/bin/bash
cd ~/workspace/universal-walk-leonida-v18/work
mkdir -p frames
export FPS=12 DUR=5 RESX=1280 RESY=720 SAMPLES=1 ATHR=0.18 BOUNCES=2 THREADS=2 TEXCAP=320 GIRL_CAP=256 TILE=16 PERSIST=1 ARM_LAYER=1
for try in $(seq 1 40); do
  A=1
  while [ -f "$(printf 'frames/f_%04d.png' $A)" ] && [ $A -le 60 ]; do A=$((A+1)); done
  if [ $A -gt 60 ]; then echo "ALL 60 FRAMES DONE"; break; fi
  for w in $(seq 1 40); do
    AV=$(free -m | awk 'NR==2{print $7}')
    if [ "$AV" -gt 2050 ]; then break; fi
    echo "wait mem avail ${AV}MB frame $A try $try $(date)"; sleep 15
  done
  echo "resume $A-60 try $try avail ${AV}MB $(date)"
  FRAME_A=$A FRAME_B=60 ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene.py -- anim >> anim.log 2>&1
  echo "exit $? frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
  sleep 5
done
echo "DRIVER DONE frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
grep -E "BLENDGATE|SELFCOLL-GATE|GAITMEASURE" anim.log | tail -6
