#!/bin/bash
set -e
cd ~/workspace/3d-show-casting/adri-hair-collision-v6
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
ffmpeg -y -framerate 4 -i work/frames/f_%04d.png \
 -vf "crop=448:298:0:0,drawtext=fontfile=$FONT:text='hair physics collision body clothes world':fontsize=16:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-34:enable='between(t,0.2,2.9)',drawtext=fontfile=$FONT:text='Adri talks hair rests on shoulders':fontsize=16:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-34:enable='between(t,3.0,5.9)',drawtext=fontfile=$FONT:text='Kiriko talks Adri reacts wind in hair':fontsize=16:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-34:enable='between(t,6.0,8.4)',drawtext=fontfile=$FONT:text='close-up hair collides stays on scalp':fontsize=16:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-34:enable='between(t,8.5,12.0)'" \
 -c:v libx264 -pix_fmt yuv420p -crf 19 -preset medium -r 4 adri-hair-collision-v6.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate,nb_frames adri-hair-collision-v6.mp4
python3 - <<'PY'
from PIL import Image
import glob
files=sorted(glob.glob('work/frames/f_*.png'))
picks=[10,35,50,72,85,100,110,118]
imgs=[Image.open(files[min(p,len(files)-1)]) for p in picks]
w,h=imgs[0].size; sw,sh=w//2,h//2
sheet=Image.new('RGB',(sw*4,sh*2),(25,25,25))
for i,im in enumerate(imgs): sheet.paste(im.resize((sw,sh)),((i%4)*sw,(i//4)*sh))
sheet.save('contact-sheet.jpg',quality=88)
print('contact',sheet.size,'frames',len(files))
PY
sha256sum adri-hair-collision-v6.mp4 contact-sheet.jpg
