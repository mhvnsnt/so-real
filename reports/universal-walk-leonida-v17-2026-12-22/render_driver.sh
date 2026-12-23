#!/bin/bash
cd ~/workspace/universal-walk-leonida-v17/work
mkdir -p frames
export FPS=12 DUR=5 RESX=1280 RESY=720 SAMPLES=1 ATHR=0.18 BOUNCES=2 THREADS=2 TEXCAP=384 TILE=16 PERSIST=1
for try in $(seq 1 30); do
  A=1
  while [ -f "$(printf 'frames/f_%04d.png' $A)" ] && [ $A -le 60 ]; do A=$((A+1)); done
  if [ $A -gt 60 ]; then echo "ALL 60 FRAMES DONE"; break; fi
  echo "resume $A-60 try $try $(date)"
  FRAME_A=$A FRAME_B=60 ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene.py -- anim >> anim.log 2>&1
  echo "exit $? frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
  sleep 5
done
echo "DRIVER DONE frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
grep -E "BLENDGATE|SELFCOLL-GATE|GAITMEASURE" anim.log | tail -6
