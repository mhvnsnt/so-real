#!/bin/bash
# Render shot-baked .blend: skips scene build + pose solvers entirely.
# Signed: Muse Fringe. Same quality floor asserted in baked_render.py.
set -u; BLEND="${BLEND:?baked.blend path}"; OUT="${OUT:-frames/f_}"
mkdir -p "$(dirname "$OUT")"
FA="${FA:-1}"; FB="${FB:-60}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
python3 "$SCRIPT_DIR/preflight.py" || exit 2
T0=$(date +%s)
timeout 10800 "${BLENDER:-$HOME/workspace/tools/blender-5.3.1-linux-x64/blender}" \
 -b "$BLEND" --python "$SCRIPT_DIR/baked_render.py" -- "$FA" "$FB" "$OUT"
echo "baked range $FA-$FB elapsed $(( $(date +%s)-T0 ))s"
