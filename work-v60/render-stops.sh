#!/bin/bash
set -u
cd ~/workspace/so-real/work-v60
BL=~/workspace/so-real/work-v14/blender-4.2.9-linux-x64/blender
mkdir -p ~/workspace/so-real/work-v60/tmp
export TMPDIR=~/workspace/so-real/work-v60/tmp WORKDIR=~/workspace/so-real/work-v60/work SAMPLES=16 TEXCAP=2048 MEGAMI_GLB=~/workspace/so-real/work-v60/work/megami-dec.glb
# stop seed camdist t
for spec in "vice 59 13 4.5" "orlando 61 15 5.5" "savannah 67 12 3.5" "dc 71 16 6.5" "liberty 73 14 7.2"; do
  set -- $spec
  echo "=== STOP $1 seed=$2 camdist=$3 t=$4 ==="
  STOP=$1 STOPSEED=$2 CAMDIST=$3 T=$4 timeout 1500 $BL -b --python scene-v60.py -- still > render-$1.log 2>&1
  echo "exit=$? $(grep -a 'V60 STOP' render-$1.log) $(grep -a 'ACTUAL_BUILDINGS' render-$1.log) $(grep -a 'STILL DONE' render-$1.log)"
  cp work/still-$4.png ~/workspace/so-real/reports/leonida-v60-quality-drive-2026-12-30/stop-$1.png
done
echo ALL_STOPS_DONE
