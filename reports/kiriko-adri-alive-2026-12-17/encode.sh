#!/bin/bash
set -e
cd ~/workspace/3d-show-casting/kiriko-adri-alive
ffmpeg -y -framerate 12 -i work/frames/f_%04d.png \
 -vf "crop=640:426:0:0,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='Kiriko + Adri alive - talk blink smile hands on hips':fontsize=19:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-64:enable='between(t,0.2,3.9)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='Kiriko talks - gesture':fontsize=19:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-64:enable='between(t,4.0,6.9)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='Adri talks - both hands':fontsize=19:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-64:enable='between(t,7.0,10.2)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='Adri turn - outfit swap dress to top+pants / Kiriko waves':fontsize=17:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-64:enable='between(t,10.3,12.6)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='both to camera - Kiriko wink, Adri double blink':fontsize=19:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-64:enable='between(t,12.7,16.0)'" \
 -c:v libx264 -pix_fmt yuv420p -crf 19 -preset medium -r 12 kiriko-adri-alive.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate,nb_frames kiriko-adri-alive.mp4
python3 - <<'PY'
from PIL import Image
import glob
files=sorted(glob.glob('work/frames/f_*.png'))
picks=[12,48,66,102,126,138,150,168,186]
imgs=[Image.open(files[min(p,len(files)-1)]) for p in picks]
w,h=imgs[0].size; sw,sh=w//2,h//2
sheet=Image.new('RGB',(sw*3,sh*3),(25,25,25))
for i,im in enumerate(imgs): sheet.paste(im.resize((sw,sh)),((i%3)*sw,(i//3)*sh))
sheet.save('contact-sheet.jpg',quality=88)
print('contact',sheet.size,'frames',len(files))
PY
sha256sum kiriko-adri-alive.mp4 contact-sheet.jpg
