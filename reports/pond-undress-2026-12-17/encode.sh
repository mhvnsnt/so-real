#!/bin/bash
# Native 60fps encode: NO interpolation, NO denoise, NO upscale. Every frame rendered.
set -e
cd ~/workspace/3d-show-casting/pond-undress
F=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
ffmpeg -y -framerate 60 -pattern_type glob -i 'frames/f_*.png' \
 -vf "drawtext=fontfile=$F:text='Pond - alive, talking, fingers moving':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,0.2,1.9)',\
drawtext=fontfile=$F:text='unties her top behind her neck':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,2.1,3.7)',\
drawtext=fontfile=$F:text='pulls cups down - cloth stretches away':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,3.9,6.1)',\
drawtext=fontfile=$F:text='slips bottoms down her thighs':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,6.5,9.1)',\
drawtext=fontfile=$F:text='pulls bottoms back up':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,9.3,11.0)',\
drawtext=fontfile=$F:text='lifts cups back, reties behind neck':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,11.1,14.1)',\
drawtext=fontfile=$F:text='redressed - wave':fontsize=15:fontcolor=white:borderw=2:x=(w-text_w)/2:y=h-36:enable='between(t,14.3,16)'" \
 -c:v libx264 -pix_fmt yuv420p -crf 18 -preset medium -r 60 pond-undress.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate,nb_frames pond-undress.mp4
python3 - <<'PY'
from PIL import Image
import glob
files=sorted(glob.glob('frames/f_*.png'))
picks=[60,198,300,360,456,528,612,732,822,924]
imgs=[Image.open(files[min(p,len(files)-1)]) for p in picks]
w,h=imgs[0].size
sheet=Image.new('RGB',(w*5,h*2),(30,30,30))
for i,im in enumerate(imgs): sheet.paste(im,((i%5)*w,(i//5)*h))
sheet.save('contact-sheet.jpg',quality=88)
print('contact',sheet.size,'frames',len(files))
PY
sha256sum pond-undress.mp4 contact-sheet.jpg
