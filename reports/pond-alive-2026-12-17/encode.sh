#!/bin/bash
set -e
cd ~/workspace/3d-show-casting/pond-alive
ffmpeg -y -framerate 2.5 -pattern_type glob -i 'frames/f_*.png' \
 -vf "minterpolate=fps=15:mi_mode=mci:mc_mode=aobmc:vsbmc=1,hqdn3d=3:2:5:3,scale=540:960:flags=lanczos,\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='Pond talking - face morphs blink smile':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,0.2,4.9)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='own hands pull bra straps - snap back':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,5.0,8.9)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='own hands panties down - back up':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,9.2,13.8)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='back strap pull - strap only snap':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,14.2,18.2)',\
drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='talking wave - alive':fontsize=20:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-70:enable='between(t,18.6,22)'" \
 -c:v libx264 -pix_fmt yuv420p -crf 19 -preset medium pond-alive.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate,nb_frames pond-alive.mp4
python3 - <<'PY'
from PIL import Image
import glob
files=sorted(glob.glob('frames/f_*.png'))
picks=[12,42,102,132,174,198,246,270,306]
imgs=[]
for p in picks:
    i=min(p//6,len(files)-1); imgs.append(Image.open(files[i]))
w,h=imgs[0].size
sheet=Image.new('RGB',(w*3,h*3),(30,30,30))
for i,im in enumerate(imgs): sheet.paste(im,((i%3)*w,(i//3)*h))
sheet.save('contact-sheet.jpg',quality=88)
print('contact',sheet.size,'frames',len(files))
PY
sha256sum pond-alive.mp4 contact-sheet.jpg
