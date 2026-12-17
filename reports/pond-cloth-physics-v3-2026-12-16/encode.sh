#!/bin/bash
set -e
cd ~/workspace/3d-show-casting/pond-cloth-physics-v3
# frames every 2nd sim frame at 15fps sim -> 7.5fps source, interpolate to 15
ffmpeg -y -framerate 7.5 -pattern_type glob -i 'frames/f_*.png' \
 -vf "minterpolate=fps=15:mi_mode=mci:mc_mode=aobmc:vsbmc=1,hqdn3d=3:2:5:3,scale=540:960:flags=lanczos,\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='grab bottom pull side - fabric tension wrinkles snap':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,0.8,4.5)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='pull cups down - straps flush connected fabric stretch':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,4.6,7.8)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='pull cups up - peel stretch snap':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,7.8,10.7)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='back G-string pull out - snap back':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,11.4,14.4)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='butt poke squish jiggle':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,14.4,15.5)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='untie halter - cups drop':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,16.2,17.4)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='hard pull - panel stretch':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,17.4,19.6)'" \
 -c:v libx264 -pix_fmt yuv420p -crf 19 -preset medium pond-cloth-physics-v3.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate,nb_frames pond-cloth-physics-v3.mp4
python3 - <<'PY'
from PIL import Image
import glob
files=sorted(glob.glob('frames/f_*.png'))
picks=[0,48,66,102,147,201,222,255,288]  # sim frames
imgs=[]
for p in picks:
    i=min(p//2,len(files)-1); imgs.append(Image.open(files[i]))
w,h=imgs[0].size
sheet=Image.new('RGB',(w*3,h*3),(30,30,30))
for i,im in enumerate(imgs): sheet.paste(im,((i%3)*w,(i//3)*h))
sheet.save('contact-sheet.jpg',quality=88)
print('contact',sheet.size,'frames',len(files))
PY
sha256sum pond-cloth-physics-v3.mp4 contact-sheet.jpg
