# So Real v37 Kaggle GPU full60 — Muse Fringe
# Dataset: marsfmmg/so-real-v37-scene-pack (private). GPU T4x2.
import subprocess, os, glob, shutil, zipfile
print(subprocess.run("nvidia-smi -L",shell=True,capture_output=True,text=True).stdout)
subprocess.run("cd /tmp && wget -q https://download.blender.org/release/Blender5.3/blender-5.3.1-linux-x64.tar.xz && tar xf blender-5.3.1-linux-x64.tar.xz",shell=True,check=True)
BL="/tmp/blender-5.3.1-linux-x64/blender"
src=glob.glob("/kaggle/input/**/scene.py",recursive=True)[0]
work="/kaggle/working/work"
if os.path.exists(work): shutil.rmtree(work)
shutil.copytree(os.path.dirname(src),work)
print("work",work,os.listdir(work))

# v37 scene fixes after dataset upload (gauntlet seg, taper, neon end-wall)
_sp=work+"/scene.py"; _s=open(_sp).read()
_reps=[
 ("_b=MEG_ARM.data.bones.get('forearm.'+_side)","_b=MEG_ARM.data.bones.get(('Left' if _side=='L' else 'Right')+'ForeArm')"),
 ("if _rl>0.052:\n                    _nr=0.052+(_rl-0.052)*0.55","if _rl>0.048:\n                    _nr=0.048+(_rl-0.048)*0.35"),
 ("[('CAFE SOL',-9.0,(1.0,0.35,0.55)),('HOTEL MAR',-4.0,(0.2,0.9,1.0)),('BAR AZUL',1.0,(1.0,0.75,0.2))]",
  "[('CAFE SOL',9.5,(1.0,0.35,0.55)),('HOTEL MAR',12.5,(0.2,0.9,1.0)),('BAR AZUL',15.5,(1.0,0.75,0.2))]"),
 ("_sx,_sy=DIR[0]*_s+PERP[0]*-10.7,DIR[1]*_s+PERP[1]*-10.7","_sx,_sy=DIR[0]*-17.5+PERP[0]*_s,DIR[1]*-17.5+PERP[1]*_s"),
 ("_cu.size=0.85","_cu.size=0.42"),
 ("(drawn_surface(_sx,_sy) or 2.51)+3.1","(drawn_surface(_sx,_sy) or 2.51)+3.4"),
]
for _a,_b in _reps:
 assert _a in _s,_a; _s=_s.replace(_a,_b)
_old="            _so.rotation_euler=Vector((PERP[0],PERP[1],0)).to_track_quat('Z','Y').to_euler()  # v37 face street/camera (was edge/back)"
_new="            _m=Matrix.Identity(4)\n            _m.col[0][:3]=(-PERP[0],-PERP[1],0); _m.col[1][:3]=(0,0,1); _m.col[2][:3]=(DIR[0],DIR[1],0); _m.col[3][:3]=_so.location\n            _so.matrix_world=_m"
assert _old in _s; _s=_s.replace(_old,_new)
open(_sp,"w").write(_s); print("v37 kernel scene patches applied")
env=dict(os.environ,WORKDIR=work,MEG_OUTFIT="a2",MEG_HAIR="flora",FPS="12",DUR="5",
 SAMPLES="2",ATHR="0.08",BOUNCES="6",DENOISE="1",RESX="1280",RESY="720",
 TEXCAP="512",GIRL_CAP="768",PROP_CAP="384",PED_CAP="768",THREADS="0",
 TILE="512",PERSIST="1",CYCLES_DEVICE="GPU",FRAME_A="1",FRAME_B="60")
open("/tmp/gpu_setup.py","w").write(
 "import bpy\np=bpy.context.preferences.addons['cycles'].preferences\n"
 "for t in ('OPTIX','CUDA'):\n p.compute_device_type=t; p.get_devices()\n"
 " if any(d.type==t for d in p.devices): break\n"
 "for d in p.devices: d.use=True\nprint('GPU',[(d.name,d.type,d.use) for d in p.devices],flush=True)\n")
r=subprocess.run([BL,"-b","--python","/tmp/gpu_setup.py","--python",work+"/scene.py","--","anim"],
 env=env,cwd=work)
print("blender rc",r.returncode)
frames=sorted(glob.glob(work+"/frames/*.png"))
print("frames",len(frames),frames[:2],frames[-2:] if frames else [])
with zipfile.ZipFile("/kaggle/working/v37-frames.zip","w",zipfile.ZIP_STORED) as z:
 for f in frames: z.write(f,os.path.basename(f))
 for extra in glob.glob(work+"/*.log")+glob.glob(work+"/*.json"):
  z.write(extra,os.path.basename(extra))
print("zip done")
