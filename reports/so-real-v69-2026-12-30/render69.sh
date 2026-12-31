#!/bin/bash
# So Real v69 vehicle entry/exit + collision gate - Muse Fringe
cd ~/workspace/so-real-v69
export WORKDIR=$HOME/workspace/so-real-graft-v58/work MEGAMI_GLB=$HOME/workspace/so-real-graft-v58/work/megami-a2only.glb MEG_OUTFIT=a2 MEG_HAIR=flora FPS=12 DUR=5 ATHR=0.08 BOUNCES=6 THREADS=${THREADS:-1} GIRL_CAP=${GIRL_CAP:-768} PROP_CAP=${PROP_CAP:-512} PED_CAP=${PED_CAP:-768} TILE=${TILE:-256} PERSIST=0 ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1 DENOISE=1 RESX=1280 RESY=720 PED_AVOID=1 GRAFT58=0
BL=$HOME/workspace/tools/blender-5.3.1-linux-x64/blender
case "$1" in
 diag68) SAMPLES=2 TEXCAP=1024 CAMMODE=drive timeout 2400 $BL -b --python scene_v69.py -- diag68 > diag68.log 2>&1; echo "diag68 exit $?"; grep -E 'ENTRY69 setup|CARGATE69|DIAG68|DRIVE|EXACTSELFCOLL|SOLE-LOCK|Traceback|Error' diag68.log | head -60;;
 check) SAMPLES=2 TEXCAP=${TEXCAP:-1024} CAMMODE=front timeout 3600 $BL -b --python scene_v69.py -- entrycheck > entrycheck.log 2>&1; echo "check exit $?"; grep -E 'ENTRYCHECK|Traceback|Error' entrycheck.log | head; grep 'CARGATE69' entrycheck.log | head -70;;
 still) SAMPLES=${SAMPLES:-4} TEXCAP=${TEXCAP:-1024} T=2.5 CAMMODE=drive69 timeout 2400 $BL -b --python scene_v69.py -- still > still69.log 2>&1; echo "still exit $?"; grep -E 'ENTRY69|QUALITYGATE|STILL DONE|Traceback|Error' still69.log | head -20;;
 anim) SAMPLES=${SAMPLES:-2} TEXCAP=${TEXCAP:-1024} CAMMODE=drive69 FRAMES_DIR=$HOME/workspace/so-real-v69/frames69 FRAME_A=${FRAME_A:-1} FRAME_B=${FRAME_B:-60} timeout 7200 $BL -b --python scene_v69.py -- anim > anim69.log 2>&1; echo "anim exit $?"; ls frames69 2>/dev/null | wc -l; grep -E 'RENDER DONE|QUALITYGATE|Traceback|Error' anim69.log | head;;
 opt) SAMPLES=2 TEXCAP=${TEXCAP:-1024} CAMMODE=front timeout 3600 $BL -b --python scene_v69.py -- opt69 > opt69.log 2>&1; echo "opt exit $?"; grep -E 'OPT69|OPTCENT|PARTBOX|Traceback|Error' opt69.log | head -n 200;;
esac
