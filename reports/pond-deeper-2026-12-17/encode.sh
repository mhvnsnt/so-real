#!/bin/bash
# Native 24fps encode: NO interpolation, NO denoise, NO upscale. Every frame rendered.
set -e
cd ~/workspace/3d-show-casting/pond-deeper
F=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
ffmpeg -y -framerate 24 -pattern_type glob -i 'frames/f_*.png' \
 -vf "drawtext=fontfile=$F:text='Pond - deeper movement':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,0.2,1.8)',\
drawtext=fontfile=$F:text='counts her fingers 1-5':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,2.0,4.0)',\
drawtext=fontfile=$F:text='pinch - grip - finger ripple':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,4.1,5.9)',\
drawtext=fontfile=$F:text='hair tuck and flip':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,6.0,6.9)',\
drawtext=fontfile=$F:text='heel raises - toe point - toe flex':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,7.0,8.8)',\
drawtext=fontfile=$F:text='foot roll - weight shift':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,8.6,9.3)',\
drawtext=fontfile=$F:text='step forward - back - pivot turn':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,9.5,11.5)',\
drawtext=fontfile=$F:text='overhead stretch - bend - twist':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,11.6,13.3)',\
drawtext=fontfile=$F:text='hip sway dance beat':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,13.4,14.8)',\
drawtext=fontfile=$F:text='crouch and rise':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,14.9,15.9)',\
drawtext=fontfile=$F:text='blow kiss - wink - wave':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,16.0,17.0)'" \
 -c:v libx264 -pix_fmt yuv420p -crf 18 -preset medium -r 24 pond-deeper.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate,nb_frames pond-deeper.mp4
python3 - <<'PY'
from PIL import Image
import glob
files=sorted(glob.glob('frames/f_*.png'))
# contact sheet from rendered frames at beat times (24fps)
times=[1.0,3.2,4.45,5.15,6.45,6.85,8.15,8.85,10.15,11.15,12.35,14.1,15.35,16.35,16.8]
picks=[min(int(t*24),len(files)-1) for t in times]
imgs=[Image.open(files[p]) for p in picks]
w,h=imgs[0].size
sheet=Image.new('RGB',(w*5,h*3),(30,30,30))
for i,im in enumerate(imgs): sheet.paste(im,((i%5)*w,(i//5)*h))
sheet.save('contact-sheet.jpg',quality=88)
print('contact',sheet.size,'frames',len(files))
PY
sha256sum pond-deeper.mp4 contact-sheet.jpg
