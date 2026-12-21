#!/usr/bin/env bash
# GTA VI own-copy export pipeline (So Real / Leonida).
# Input: readable own-copy Xbox Series GTA VI v1.0.2.1 folder holding
# game_scarlett_master.exe + .rpf archives. Exports stay LOCAL ONLY:
# never commit game meshes/textures/animations to any repo.
set -euo pipefail
GAME="${1:?usage: export_gta6.sh /path/to/own-copy-gta6-folder [out-dir]}"
OUT="${2:-$HOME/workspace/gta6-exports-local}"
test -f "$GAME/game_scarlett_master.exe" || { echo "no game_scarlett_master.exe in $GAME"; exit 1; }
ls "$GAME"/*.rpf >/dev/null
mkdir -p "$OUT"/{vehicles,buildings,props,textures,anims,characters,world}
# SixNG (holdmysocks/SixNG, Linux CLI): index once, then targeted exports.
# Build: cargo build --release in tools/SixNG, or use release binary.
SIXNG="${SIXNG:-sixng}"
export SIXNG_GAME="$GAME" SIXNG_WORK="$OUT/.sixng-work"
"$SIXNG" info
"$SIXNG" index            # levels.rpf ~523k entries, resumable
# Characters + feminine walk/idle clips (clip names from: sixng anim list)
# "$SIXNG" outfit <female_ped> -o "$OUT/anims/female_walk.glb" --anim-only \
#   --clip "gameplay@move@...walk..."
# Vehicles / map models / textures / placements: use sixng GUI job queue or
# CLI export filters per category; output GLB 1unit=1m Y-up + PNG/DDS.
# vicerpf alternative (Windows): vicerpf extract levels.rpf -o out -r
#   keys read from your own exe: vicerpf --exe "$GAME/game_scarlett_master.exe"
echo "Exports in $OUT (local only). Wire GLBs into universal-walk scene env slot."
