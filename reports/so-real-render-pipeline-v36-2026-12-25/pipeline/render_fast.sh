#!/bin/bash
# So Real fast render — industry farm pattern, NO quality drop.
# Signed: Muse Fringe. Quality floor = v35 settings, asserted, never cut.
# Speed levers (all quality-neutral): all CPU cores (was THREADS=1),
# tile 512 (was 32), persistent data, light tree + spatial splits +
# curves BVH via scene_patch.py, frame-range sharding for farm nodes,
# resume-by-existing-frame, per-frame timing log.
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WORK="${WORK:?set WORK=scene work dir}"; cd "$WORK" || exit 1
export MEG_OUTFIT=a2 MEG_HAIR=flora FPS=12 DUR=5 PED_AVOID=1 ARM_LAYER=1 FOOTIK=1 IDLE_RELAX=1
# --- quality floor, locked at v35 (above v20 floor). Do not lower. ---
export SAMPLES=2 ATHR=0.08 BOUNCES=6 DENOISE=1 RESX=1280 RESY=720
export TEXCAP=512 GIRL_CAP=768 PROP_CAP=384 PED_CAP=768
# --- speed, quality-neutral ---
export THREADS="${THREADS:-0}"          # 0 = auto-detect all cores
export TILE="${TILE:-512}" PERSIST=1
export WORKDIR="$WORK" MEGAMI_GLB="${MEGAMI_GLB:-$WORK/megami-a2only.glb}"
BLENDER="${BLENDER:-$HOME/workspace/tools/blender-5.3.1-linux-x64/blender}"
FA="${FA:-1}"; FB="${FB:-60}"; SHARD="${SHARD:-0}"; SHARDS="${SHARDS:-1}"
mkdir -p frames logs
# preflight gate: fail loud before burning time
python3 "$SCRIPT_DIR/preflight.py" || exit 2
# one Blender process per contiguous missing range: scene build +
# BVH/texture load amortized, persistent data reuses across frames.
# Sharding = contiguous ranges per farm node (SHARD/SHARDS).
SPAN=$(( (FB-FA+SHARDS) / SHARDS )); SA=$(( FA + SHARD*SPAN )); SB=$(( SA+SPAN-1 ))
[ "$SB" -gt "$FB" ] && SB=$FB
while :; do
  A=$SA; while [ $A -le $SB ] && [ -f "$(printf 'frames/f_%04d.png' $A)" ]; do A=$((A+1)); done
  [ $A -gt $SB ] && break
  B=$A; while [ $B -lt $SB ] && [ ! -f "$(printf 'frames/f_%04d.png' $((B+1)))" ]; do B=$((B+1)); done
  while :; do AV=$(free -m|awk 'NR==2{print $7}'); NB=$(pgrep -c -x blender||true)
    [ "$AV" -gt "${MIN_AVAIL_MB:-2200}" ] && [ "$NB" -eq 0 ] && break
    echo "wait avail=${AV}MB blender=$NB f$A-$B $(date +%T)"; sleep 20; done
  echo "render range $A-$B threads=$THREADS tile=$TILE $(date +%T)"; T0=$(date +%s)
  FRAME_A=$A FRAME_B=$B timeout 10800 "$BLENDER" -b --python "${SCENE:-scene.py}" \
    -- anim >> "logs/anim_shard${SHARD}.log" 2>&1; RC=$?
  echo "exit $RC range $A-$B elapsed $(( $(date +%s)-T0 ))s $(date +%T)"
  [ $RC -ne 0 ] && sleep 10
done
echo "SHARD $SHARD/$SHARDS DONE $(ls frames/f_*.png 2>/dev/null|wc -l) frames"
