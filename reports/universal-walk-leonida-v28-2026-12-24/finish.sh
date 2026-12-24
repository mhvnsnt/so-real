#!/bin/bash
# v27 Megami trio proof: encode contiguous rendered chunk f10-21.
set -e
cd ~/workspace/universal-walk-leonida-v27
FRAMES=$(ls work/frames/f_*.png | sort)
N=$(echo "$FRAMES" | wc -l)
FIRST=$(echo "$FRAMES" | head -1 | sed 's/.*f_0*\([0-9]*\)\.png/\1/')
LAST=$(echo "$FRAMES" | tail -1 | sed 's/.*f_0*\([0-9]*\)\.png/\1/')
echo "frames $N first $FIRST last $LAST"
OUT=universal-walk-leonida-v27-megami-trio${N}.mp4
ffmpeg -y -framerate 12 -start_number "$FIRST" -i work/frames/f_%04d.png -frames:v "$N" -c:v libx264 -pix_fmt yuv420p -crf 16 -preset slow -r 12 "$OUT" 2>&1 | tail -3
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames,duration -of default=noprint_wrappers=1 "$OUT"
pick(){ ls work/frames/f_*.png | sort | sed -n "${1}p"; }
ffmpeg -y -i "$(pick 1)" -i "$(pick 5)" -i "$(pick 9)" -i "$(pick $N)" \
 -filter_complex "[0:v]scale=960:540,drawtext=text='Megami afro reseated trio':x=10:y=10:fontsize=32:fontcolor=white:box=1:boxcolor=black@0.6[a];[1:v]scale=960:540,drawtext=text='blend in hand on hip':x=10:y=10:fontsize=32:fontcolor=white:box=1:boxcolor=black@0.6[b];[2:v]scale=960:540,drawtext=text='regal walk counter-swing':x=10:y=10:fontsize=32:fontcolor=white:box=1:boxcolor=black@0.6[c];[3:v]scale=960:540,drawtext=text='trio walking Dani behind':x=10:y=10:fontsize=32:fontcolor=white:box=1:boxcolor=black@0.6[d];[a][b]hstack[top];[c][d]hstack[bot];[top][bot]vstack" \
 -frames:v 1 contact-sheet.jpg 2>&1 | tail -2
# Megami closeup crop centre from a walk frame
ffmpeg -y -i "$(pick 9)" -vf "crop=520:620:380:40,scale=780:930" -frames:v 1 megami-closeup.jpg 2>&1 | tail -2
sha256sum "$OUT" contact-sheet.jpg megami-closeup.jpg; ls -lh "$OUT" contact-sheet.jpg megami-closeup.jpg
grep -E "QUALITYGATE|PEDAVOID-GATE|FOOTIK-REPORT|GAITMEASURE|SELFCOLL-GATE|TRIOGATE" work/anim.log | tail -14 || true
