#!/bin/bash
set -e
cd ~/workspace/universal-walk-leonida-v19
N=$(ls work/frames/f_*.png | wc -l)
echo "frames $N"
ffmpeg -y -framerate 12 -i work/frames/f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -r 12 universal-walk-leonida-v19.mp4 2>&1 | tail -3
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames,duration -of default=noprint_wrappers=1 universal-walk-leonida-v19.mp4
# contact sheet frames 1/20/40/60 labelled
ffmpeg -y -i work/frames/f_0001.png -i work/frames/f_0020.png -i work/frames/f_0040.png -i work/frames/f_0060.png \
 -filter_complex "[0:v]scale=640:360,drawtext=text='f1 idle':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[a];[1:v]scale=640:360,drawtext=text='f20 walk':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[b];[2:v]scale=640:360,drawtext=text='f40 walk':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[c];[3:v]scale=640:360,drawtext=text='f60 idle':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[d];[a][b]hstack[top];[c][d]hstack[bot];[top][bot]vstack" \
 -frames:v 1 contact-sheet.jpg 2>&1 | tail -2
sha256sum universal-walk-leonida-v19.mp4 contact-sheet.jpg
ls -lh universal-walk-leonida-v19.mp4 contact-sheet.jpg
grep -E "GAITMEASURE|SELFCOLL-GATE|PED Dani|PED Lilith" work/anim.log | tail -12
echo "FLOORGATE lines: $(grep -c FLOORGATE work/anim.log) HAIRGATE lines: $(grep -c HAIRGATE work/anim.log)"
grep FLOORGATE work/anim.log | awk '{print $5}' | sort -u | head
grep HAIRGATE work/anim.log | awk '{print $4}' | sort -u | head
