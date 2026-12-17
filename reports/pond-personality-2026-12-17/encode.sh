#!/bin/bash
# Native 12fps encode: NO minterpolate, NO denoise, NO upscale.
set -e
cd ~/workspace/3d-show-casting/pond-personality
ffmpeg -y -framerate 12 -pattern_type glob -i 'frames/f_*.png' \
 -vf "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='Pond - hands on hips, look around, blink':fontsize=17:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-44:enable='between(t,0.2,3.7)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='pulls front - strings stretch, not stick':fontsize=17:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-44:enable='between(t,4.0,7.1)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='snap back - sexy idle':fontsize=17:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-44:enable='between(t,7.4,10.3)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='pulls hip string out - stretch snap':fontsize=17:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-44:enable='between(t,10.6,13.2)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='Pond personality v1':fontsize=17:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-44:enable='between(t,13.5,15)'" \
 -c:v libx264 -pix_fmt yuv420p -crf 18 -preset medium pond-personality.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate,nb_frames pond-personality.mp4
python3 - <<'PY'
from PIL import Image
import glob
files=sorted(glob.glob('frames/f_*.png'))
picks=[18,38,70,90,114,146,160,176]
imgs=[Image.open(files[min(p,len(files)-1)]) for p in picks]
w,h=imgs[0].size
sheet=Image.new('RGB',(w*4,h*2),(30,30,30))
for i,im in enumerate(imgs): sheet.paste(im,((i%4)*w,(i//4)*h))
sheet.save('contact-sheet.jpg',quality=88)
print('contact',sheet.size,'frames',len(files))
PY
sha256sum pond-personality.mp4 contact-sheet.jpg
