#!/bin/bash
# So Real v67 interiors/living/clothing/Dani/dance/drive full60 - Muse Fringe
cd ~/workspace/so-real-v67
export WORKDIR=$HOME/workspace/so-real-graft-v58/work MEGAMI_GLB=$HOME/workspace/so-real-graft-v58/work/megami-a2only.glb MEG_OUTFIT=a2 MEG_HAIR=flora FPS=12 DUR=5 SAMPLES=${SAMPLES:-4} ATHR=0.08 BOUNCES=6 THREADS=2 TEXCAP=${TEXCAP:-2048} GIRL_CAP=768 PROP_CAP=512 PED_CAP=768 TILE=512 PERSIST=1 ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1 DENOISE=1 RESX=1280 RESY=720 PED_AVOID=1 GRAFT58=0
BL=$HOME/workspace/tools/blender-5.3.1-linux-x64/blender
case "$1" in
 still) T=${T:-2.5} CAMMODE=${CAMMODE:-front} timeout 2400 $BL -b --python scene_v67.py -- still > render67-still.log 2>&1; echo "still exit $?"; grep -E 'PED |PEDRESTORE|PEDAVOID|PEDGATE|QUALITYGATE|SELFCOLL|STILL DONE|Traceback|Error' render67-still.log | head -40;;
 dance) T=${T:-2.5} DANCE=1 CAMMODE=front timeout 2400 $BL -b --python scene_v67.py -- still > render67-dance.log 2>&1; echo "dance exit $?"; grep -E 'DANCELAYER|STILL DONE|Traceback' render67-dance.log | head;;
 anim) mkdir -p frames; FRAME_A=${FRAME_A:-1} FRAME_B=${FRAME_B:-60} timeout 7200 $BL -b --python scene_v67.py -- anim > render67-anim.log 2>&1; echo "anim exit $?"; ls frames | wc -l; grep -E 'PEDAVOID|QUALITYGATE|RENDER DONE|Traceback' render67-anim.log | head;;
esac
