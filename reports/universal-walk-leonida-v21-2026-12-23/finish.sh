#!/bin/bash
set -e
cd ~/workspace/universal-walk-leonida-v21
N=$(ls work/frames/f_*.png | wc -l); echo "frames $N"
OUT=universal-walk-leonida-v21.mp4
if [ "$N" -lt 60 ]; then OUT=universal-walk-leonida-v21-chunk${N}.mp4; fi
ffmpeg -y -framerate 12 -i work/frames/f_%04d.png -vf hqdn3d=6:4:8:6 -c:v libx264 -pix_fmt yuv420p -crf 18 -r 12 "$OUT" 2>&1 | tail -3
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames,duration -of default=noprint_wrappers=1 "$OUT"
F60=work/frames/f_0060.png; [ -f "$F60" ] || F60=$(ls work/frames/f_*.png | tail -1)
ffmpeg -y -i work/frames/f_0001.png -i work/frames/f_0010.png -i work/frames/f_0030.png -i "$F60" \
 -filter_complex "[0:v]scale=640:360,drawtext=text='f1 idle relaxed':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[a];[1:v]scale=640:360,drawtext=text='f10 idle relaxed':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[b];[2:v]scale=640:360,drawtext=text='f30 walk':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[c];[3:v]scale=640:360,drawtext=text='last idle relaxed':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[d];[a][b]hstack[top];[c][d]hstack[bot];[top][bot]vstack" \
 -frames:v 1 contact-sheet.jpg 2>&1 | tail -2
sha256sum "$OUT" contact-sheet.jpg; ls -lh "$OUT" contact-sheet.jpg
grep -E "FOOTIK-REPORT|GAITMEASURE|SELFCOLL-GATE" work/anim.log | tail -12 || true
echo "FLOORGATE: $(grep -c FLOORGATE work/anim.log) HAIRGATE: $(grep -c HAIRGATE work/anim.log)"
