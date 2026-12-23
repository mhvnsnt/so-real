#!/bin/bash
# v19: TEXCAP 384 remaining (f1-15 640, f16-22 512, repeated render OOM under parallel lanes) / GIRL_CAP 512 / PROP+PED 256 (v18 was 320/256/256).
# Memory-wait + resumable 15-frame chunks; never present chunk as full.
cd ~/workspace/universal-walk-leonida-v19/work
mkdir -p frames
export FPS=12 DUR=5 RESX=1280 RESY=720 SAMPLES=1 ATHR=0.18 BOUNCES=2 THREADS=2 TEXCAP=384 GIRL_CAP=512 PROP_CAP=256 PED_CAP=256 TILE=16 PERSIST=1 ARM_LAYER=1
for try in $(seq 1 80); do
  A=1
  while [ -f "$(printf 'frames/f_%04d.png' $A)" ] && [ $A -le 60 ]; do A=$((A+1)); done
  if [ $A -gt 60 ]; then echo "ALL 60 FRAMES DONE"; break; fi
  B=$((A+9)); if [ $B -gt 60 ]; then B=60; fi
  for w in $(seq 1 120); do
    AV=$(free -m | awk 'NR==2{print $7}')
    if [ "$AV" -gt 2400 ]; then break; fi
    echo "wait mem avail ${AV}MB frame $A try $try $(date)"; sleep 20
  done
  echo "resume $A-$B try $try avail ${AV}MB $(date)"
  FRAME_A=$A FRAME_B=$B ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene.py -- anim >> anim.log 2>&1
  echo "exit $? frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
  sleep 5
done
echo "DRIVER DONE frames=$(ls frames/f_*.png 2>/dev/null | wc -l)"
grep -E "BLENDGATE|SELFCOLL-GATE|GAITMEASURE|PED Dani|PED Lilith" anim.log | tail -8
