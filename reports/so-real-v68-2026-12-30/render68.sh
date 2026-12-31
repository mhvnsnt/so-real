#!/bin/bash
# So Real v68 enterable cafe + authored drive pose - Muse Fringe
cd ~/workspace/so-real-v68
export WORKDIR=$HOME/workspace/so-real-graft-v58/work MEGAMI_GLB=$HOME/workspace/so-real-graft-v58/work/megami-a2only.glb MEG_OUTFIT=a2 MEG_HAIR=flora FPS=12 DUR=5 SAMPLES=${SAMPLES:-4} ATHR=0.08 BOUNCES=6 THREADS=${THREADS:-1} TEXCAP=${TEXCAP:-2048} GIRL_CAP=768 PROP_CAP=512 PED_CAP=768 TILE=${TILE:-256} PERSIST=${PERSIST:-0} ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1 DENOISE=1 RESX=1280 RESY=720 PED_AVOID=1 GRAFT58=0
BL=$HOME/workspace/tools/blender-5.3.1-linux-x64/blender
case "$1" in
 cafe) T=${T:-2.5} CAMMODE=cafe timeout 2400 $BL -b --python scene_v68.py -- still > render68-cafe.log 2>&1; echo "cafe exit $?"; grep -E 'CAFE|QUALITYGATE|SELFCOLL|EXACTSELFCOLL|SOLE-LOCK|PEDAVOID-GATE|STILL DONE|Traceback|Error' render68-cafe.log | head -50; cp -f $WORKDIR/still-${T:-2.5}.png still-v68-interior.png 2>/dev/null; ls -la still-v68-interior.png 2>/dev/null;;
 drive) T=${T:-2.5} CAMMODE=drive timeout 2400 $BL -b --python scene_v68.py -- still > render68-drive.log 2>&1; echo "drive exit $?"; grep -E 'DRIVE|QUALITYGATE|SELFCOLL|EXACTSELFCOLL|SOLE-LOCK|STILL DONE|Traceback|Error' render68-drive.log | head -50; cp -f $WORKDIR/still-${T:-2.5}.png still-v68-drive.png 2>/dev/null; ls -la still-v68-drive.png 2>/dev/null;;
 front) T=${T:-2.5} CAMMODE=front timeout 2400 $BL -b --python scene_v68.py -- still > render68-front.log 2>&1; echo "front exit $?"; grep -E 'QUALITYGATE|SELFCOLL|EXACTSELFCOLL|SOLE-LOCK|PEDAVOID-GATE|STILL DONE|Traceback|Error' render68-front.log | head -50; cp -f $WORKDIR/still-${T:-2.5}.png still-v68-front.png 2>/dev/null; ls -la still-v68-front.png 2>/dev/null;;
 anim) SAMPLES=${SAMPLES:-2} mkdir -p frames; FRAME_A=${FRAME_A:-1} FRAME_B=${FRAME_B:-60} timeout 7200 $BL -b --python scene_v68.py -- anim > render68-anim.log 2>&1; echo "anim exit $?"; ls frames | wc -l; grep -E 'PEDAVOID-GATE|QUALITYGATE|RENDER DONE|Traceback' render68-anim.log | head;;
esac
