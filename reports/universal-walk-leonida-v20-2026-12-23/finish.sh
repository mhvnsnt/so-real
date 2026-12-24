#!/bin/bash
set -e
cd ~/workspace/universal-walk-leonida-v20
N=$(ls work/frames/f_*.png | wc -l); echo "frames $N"
ffmpeg -y -framerate 12 -i work/frames/f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -r 12 universal-walk-leonida-v20.mp4 2>&1 | tail -3
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames,duration -of default=noprint_wrappers=1 universal-walk-leonida-v20.mp4
ffmpeg -y -i work/frames/f_0001.png -i work/frames/f_0020.png -i work/frames/f_0040.png -i work/frames/f_0060.png \
 -filter_complex "[0:v]scale=640:360,drawtext=text='f1 idle planted':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[a];[1:v]scale=640:360,drawtext=text='f20 walk footIK':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[b];[2:v]scale=640:360,drawtext=text='f40 walk footIK':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[c];[3:v]scale=640:360,drawtext=text='f60 idle planted':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[d];[a][b]hstack[top];[c][d]hstack[bot];[top][bot]vstack" \
 -frames:v 1 contact-sheet.jpg 2>&1 | tail -2
# foot closeup sheet: crop lower half frames 20/28/36/44
ffmpeg -y -i work/frames/f_0020.png -i work/frames/f_0028.png -i work/frames/f_0036.png -i work/frames/f_0044.png \
 -filter_complex "[0:v]crop=1280:360:0:360,scale=640:180,drawtext=text='f20 feet':x=10:y=10:fontsize=24:fontcolor=white:box=1:boxcolor=black@0.6[a];[1:v]crop=1280:360:0:360,scale=640:180,drawtext=text='f28 feet':x=10:y=10:fontsize=24:fontcolor=white:box=1:boxcolor=black@0.6[b];[2:v]crop=1280:360:0:360,scale=640:180,drawtext=text='f36 feet':x=10:y=10:fontsize=24:fontcolor=white:box=1:boxcolor=black@0.6[c];[3:v]crop=1280:360:0:360,scale=640:180,drawtext=text='f44 feet':x=10:y=10:fontsize=24:fontcolor=white:box=1:boxcolor=black@0.6[d];[a][b]hstack[top];[c][d]hstack[bot];[top][bot]vstack" \
 -frames:v 1 foot-closeup-sheet.jpg 2>&1 | tail -2
sha256sum universal-walk-leonida-v20.mp4 contact-sheet.jpg foot-closeup-sheet.jpg
ls -lh universal-walk-leonida-v20.mp4 contact-sheet.jpg foot-closeup-sheet.jpg
grep -E "FOOTIK-REPORT|GAITMEASURE|SELFCOLL-GATE" work/anim.log | tail -12
echo "FOOTIKGATE lines: $(grep -c FOOTIKGATE work/anim.log) FLOORGATE: $(grep -c FLOORGATE work/anim.log) HAIRGATE: $(grep -c HAIRGATE work/anim.log)"
