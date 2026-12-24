#!/bin/bash
# v25 Dani hydrant avoidance proof: encode contiguous rendered chunk.
set -e
cd ~/workspace/universal-walk-leonida-v25
FRAMES=$(ls work/frames/f_*.png | sort)
N=$(echo "$FRAMES" | wc -l)
FIRST=$(echo "$FRAMES" | head -1 | sed 's/.*f_0*\([0-9]*\)\.png/\1/')
LAST=$(echo "$FRAMES" | tail -1 | sed 's/.*f_0*\([0-9]*\)\.png/\1/')
echo "frames $N first $FIRST last $LAST"
OUT=universal-walk-leonida-v25-dani-avoid${N}.mp4
ffmpeg -y -framerate 12 -start_number "$FIRST" -i work/frames/f_%04d.png -frames:v "$N" -c:v libx264 -pix_fmt yuv420p -crf 16 -preset slow -r 12 "$OUT" 2>&1 | tail -3
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames,duration -of default=noprint_wrappers=1 "$OUT"
pick(){ ls work/frames/f_*.png | sort | sed -n "${1}p"; }
ffmpeg -y -i "$(pick 1)" -i "$(pick 5)" -i "$(pick 9)" -i "$(pick $N)" \
 -filter_complex "[0:v]scale=960:540,drawtext=text='Dani steers to hydrant':x=10:y=10:fontsize=32:fontcolor=white:box=1:boxcolor=black@0.6[a];[1:v]scale=960:540,drawtext=text='capsule clear':x=10:y=10:fontsize=32:fontcolor=white:box=1:boxcolor=black@0.6[b];[2:v]scale=960:540,drawtext=text='passing hydrant no clip':x=10:y=10:fontsize=32:fontcolor=white:box=1:boxcolor=black@0.6[c];[3:v]scale=960:540,drawtext=text='return to lane':x=10:y=10:fontsize=32:fontcolor=white:box=1:boxcolor=black@0.6[d];[a][b]hstack[top];[c][d]hstack[bot];[top][bot]vstack" \
 -frames:v 1 contact-sheet.jpg 2>&1 | tail -2
# Dani/hydrant closeup crop from a passing frame (left background)
ffmpeg -y -i "$(pick 9)" -vf "crop=520:620:40:60,scale=780:930" -frames:v 1 dani-hydrant-closeup.jpg 2>&1 | tail -2
sha256sum "$OUT" contact-sheet.jpg dani-hydrant-closeup.jpg; ls -lh "$OUT" contact-sheet.jpg dani-hydrant-closeup.jpg
grep -E "QUALITYGATE|PEDAVOID-GATE|FOOTIK-REPORT" work/anim.log | tail -6 || true
grep "PEDGATE Dani" work/anim.log | tail -16 || true
echo "FLOORGATE: $(grep -c FLOORGATE work/anim.log) HAIRGATE: $(grep -c HAIRGATE work/anim.log) QUALITYGATE: $(grep -c QUALITYGATE work/anim.log) PEDAVOID: $(grep -c PEDAVOID-GATE work/anim.log)"
