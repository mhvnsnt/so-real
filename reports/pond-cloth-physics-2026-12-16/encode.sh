#!/bin/bash
set -e
cd ~/workspace/3d-show-casting/pond-cloth-physics
# frames rendered every 2nd sim frame at 15fps sim -> 7.5fps source, interpolate to 15
ffmpeg -y -framerate 7.5 -pattern_type glob -i 'frames/f_*.png' \
 -vf "minterpolate=fps=15:mi_mode=mci:mc_mode=aobmc:vsbmc=1,hqdn3d=4:3:6:4,scale=480:854:flags=lanczos,\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='grab bottom pull side - stretch - snap back':fontsize=17:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-64:enable='between(t,1,4.6)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='pull cups down - straps stay connected':fontsize=17:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-64:enable='between(t,5,7.9)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='pull top up - deeper stretch':fontsize=17:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-64:enable='between(t,8.2,10.6)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='back G-string pull out - snap back - butt jiggle':fontsize=16:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-64:enable='between(t,11.4,15.3)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='untie halter - cups drop hang by underband':fontsize=16:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-64:enable='between(t,16,17)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='tear - hip strap stitches break':fontsize=17:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-64:enable='between(t,17,19)'" \
 -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium pond-cloth-physics.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate,nb_frames pond-cloth-physics.mp4
# contact sheet from source frames at beat peaks
python3 - <<'PY'
from PIL import Image
import glob
files=sorted(glob.glob('frames/f_*.png'))
# sim frame -> file index fr/2 ; peaks t: 0,3.0,7.0,10.0,13.0,14.6,16.8,18.6
picks=[0,45,105,150,195,219,252,279]
imgs=[]
for p in picks:
    i=min(p//2,len(files)-1); imgs.append(Image.open(files[i]))
w,h=imgs[0].size
sheet=Image.new('RGB',(w*4,h*2),(30,30,30))
for i,im in enumerate(imgs): sheet.paste(im,((i%4)*w,(i//4)*h))
sheet.save('contact-sheet.jpg',quality=88)
print('contact',sheet.size)
PY
sha256sum pond-cloth-physics.mp4 contact-sheet.jpg
