#!/bin/bash
set -e
cd ~/workspace/kiriko-adri-leonida-alive-dec19
ffmpeg -y -framerate 12 -i work/frames/f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 20 -r 12 kiriko-adri-leonida-alive.mp4
ffmpeg -y -i kiriko-adri-leonida-alive.mp4 -vf "select='eq(n\,12)+eq(n\,48)+eq(n\,84)+eq(n\,120)+eq(n\,138)',tile=5x1" -frames:v 1 contact-sheet.jpg
ffprobe -v error -show_entries stream=width,height,r_frame_rate,nb_frames -show_entries format=duration -of default=noprint_wrappers=1 kiriko-adri-leonida-alive.mp4
sha256sum kiriko-adri-leonida-alive.mp4 contact-sheet.jpg
