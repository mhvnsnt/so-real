#!/bin/bash
cd ~/workspace/universal-walk-leonida-v32/work; mkdir -p frames
export WORKDIR=~/workspace/universal-walk-leonida-v32/work MEGAMI_GLB=~/workspace/universal-walk-leonida-v32/work/megami-a2only.glb MEG_OUTFIT=a2 MEG_HAIR=flora FPS=12 DUR=5 SAMPLES=2 ATHR=0.08 BOUNCES=4 THREADS=1 TEXCAP=512 GIRL_CAP=768 PROP_CAP=384 PED_CAP=768 TILE=32 PERSIST=1 ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1 DENOISE=1 RESX=1280 RESY=720 PED_AVOID=1
FA=${FA:-1}; FB=${FB:-60}
for try in $(seq 1 200); do
 A=$FA; while [ -f "$(printf 'frames/f_%04d.png' $A)" ] && [ $A -le $FB ]; do A=$((A+1)); done
 [ $A -gt $FB ] && { echo ALL DONE $(ls frames/f_*.png|wc -l); break; }
 B=$FB; [ $B -gt $FB ] && B=$FB
 for w in $(seq 1 1440); do AV=$(free -m|awk 'NR==2{print $7}'); NB=$(pgrep -c -x blender||true); [ "$AV" -gt 2200 ] && [ "$NB" -eq 0 ] && break; echo "wait avail $AV blender $NB f$A $(date)"; sleep 20; done
 echo "render $A-$B avail $AV $(date)"
 FRAME_A=$A FRAME_B=$B timeout 10800 ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python scene.py -- anim >> anim.log 2>&1
 echo "exit $? frames=$(ls frames/f_*.png 2>/dev/null|wc -l) $(date)"; grep -E "SELFCOLL megami|SOLE-LOCK FAIL|QUALITYGATE|AssertionError|Traceback" anim.log|tail -4; sleep 5
done
