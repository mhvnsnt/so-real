# Frame gates for v14 env proof: count, size, motion, non-blank, traffic colour presence
import os,sys,json
from PIL import Image
import numpy as np
d=sys.argv[1] if len(sys.argv)>1 else os.path.expanduser('~/workspace/so-real/work-v14/frames')
files=sorted(f for f in os.listdir(d) if f.endswith('.png'))
res={'frames':len(files),'gates':{}}
prev=None; diffs=[]; reds=[]
for f in files:
    im=np.asarray(Image.open(os.path.join(d,f)).convert('RGB')).astype(float)
    if prev is not None: diffs.append(float(np.abs(im-prev).mean()))
    prev=im
    r,g,b=im[:,:,0],im[:,:,1],im[:,:,2]
    reds.append(int(((r>150)&(g<90)&(b<90)).sum()))
res['size']=list(Image.open(os.path.join(d,files[0])).size) if files else None
res['mean_frame_diff']=round(float(np.mean(diffs)),3) if diffs else 0
res['min_frame_diff']=round(float(np.min(diffs)),3) if diffs else 0
res['red_traffic_px_max']=max(reds) if reds else 0
res['gates']['FRAMECOUNT_60']=len(files)==60
res['gates']['NATIVE_HD_1280x720']=res['size']==[1280,720]
res['gates']['MOTION_EVERY_FRAME']=res['min_frame_diff']>0.05
res['gates']['TRAFFIC_VISIBLE_RED_PX_GT_200']=res['red_traffic_px_max']>200
print(json.dumps(res,indent=1))
