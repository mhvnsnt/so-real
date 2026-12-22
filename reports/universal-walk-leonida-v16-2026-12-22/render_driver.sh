#!/bin/bash
cd ~/workspace/universal-walk-leonida-v16/work
mkdir -p frames
export FPS=12 DUR=5 RESX=1280 RESY=720 SAMPLES=2 ATHR=0.12 BOUNCES=3 THREADS=2 TEXCAP=768 TILE=32 PERSIST=1
for try in $(seq 1 30); do
  A=1
  while [ -f "$(printf 'frames/f_%04d.png' $A)" ] && [ $A -le 36 ]; do A=$((A+1)); done
  if [ $A -gt 36 ]; then echo "ALL 36 FRAMES DONE"; break; fi
  echo "resume $A-36 try $try $(date)"
  FRAME_A=$A FRAME_B=36 ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene.py -- anim >> anim.log 2>&1
  echo "exit $? frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
  sleep 5
done
echo "DRIVER DONE frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
grep -E "BLENDGATE|SELFCOLL-GATE|GAITMEASURE" anim.log | tail -6
