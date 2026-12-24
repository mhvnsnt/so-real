#!/bin/bash
# v23 Dani fix proof, adapted to actual contiguous frames f37-48 (12f).
# Full 24f not feasible this session: repeated OOM kills under parallel
# lanes + two service restarts killed the driver; 12f is the proof segment.
set -e
cd ~/workspace/universal-walk-leonida-v23
N=0; f=37
while [ -f "$(printf 'work/frames/f_%04d.png' $f)" ]; do N=$((N+1)); f=$((f+1)); done
echo "contiguous frames from f37: $N"
ffmpeg -y -framerate 12 -start_number 37 -i work/frames/f_%04d.png -frames:v $N -c:v libx264 -pix_fmt yuv420p -crf 16 -r 12 universal-walk-leonida-v23-dani-fix${N}.mp4 2>&1 | tail -3
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames,duration -of default=noprint_wrappers=1 universal-walk-leonida-v23-dani-fix${N}.mp4
ffmpeg -y -i work/frames/f_0037.png -i work/frames/f_0041.png -i work/frames/f_0045.png -i work/frames/f_0048.png \
 -filter_complex "[0:v]scale=640:360,drawtext=text='f37 Dani fixed':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[a];[1:v]scale=640:360,drawtext=text='f41 walk':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[b];[2:v]scale=640:360,drawtext=text='f45 walk':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[c];[3:v]scale=640:360,drawtext=text='f48 Dani background':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[d];[a][b]hstack[top];[c][d]hstack[bot];[top][bot]vstack" \
 -frames:v 1 contact-sheet.jpg 2>&1 | tail -2
python3 -c "
from PIL import Image
im=Image.open('work/frames/f_0048.png').convert('RGB'); w,h=im.size
c=im.crop((int(w*0.13),int(h*0.15),int(w*0.42),int(h*0.75)))
c=c.resize((c.width*2,c.height*2),Image.LANCZOS)
c.save('dani-closeup-f48.jpg',quality=92)
print('closeup',c.size)
"
sha256sum universal-walk-leonida-v23-dani-fix${N}.mp4 contact-sheet.jpg dani-closeup-f48.jpg
grep -E "PED Dani|PED gear|PEDGATE Dani" work/anim.log | tail -6 || true
