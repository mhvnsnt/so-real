# Kaggle T4x2 off-VM render (free ~30 GPU-h/wk, 12h sessions).
# Signed: Muse Fringe. Upload scene pack as Kaggle dataset, GPU=T4x2,
# run this cell. Cycles OptiX/CUDA, same quality floor, frames to
# /kaggle/working/frames. Personal/non-commercial terms apply.
import subprocess, os, glob
# 1) official Blender linux build into scratch
subprocess.run("cd /tmp && wget -q https://download.blender.org/release/Blender5.3/blender-5.3.1-linux-x64.tar.xz && tar xf blender-5.3.1-linux-x64.tar.xz", shell=True, check=True)
BL = "/tmp/blender-5.3.1-linux-x64/blender"
src = glob.glob("/kaggle/input/**/scene.py", recursive=True)[0]
work = os.path.dirname(src)
env = dict(os.environ, WORKDIR=work, MEG_OUTFIT="a2", MEG_HAIR="flora",
           FPS="12", DUR="5", SAMPLES="2", ATHR="0.08", BOUNCES="6",
           DENOISE="1", RESX="1280", RESY="720", TEXCAP="512",
           GIRL_CAP="768", PROP_CAP="384", PED_CAP="768", THREADS="0",
           TILE="512", PERSIST="1", CYCLES_DEVICE="GPU",
           FRAME_A=os.environ.get("FRAME_A","1"),
           FRAME_B=os.environ.get("FRAME_B","60"))
# GPU enable: preferences script sets OptiX else CUDA, all devices on
open("/tmp/gpu_setup.py","w").write(
 "import bpy\np=bpy.context.preferences.addons['cycles'].preferences\n"
 "for t in ('OPTIX','CUDA'):\n p.compute_device_type=t; p.get_devices()\n"
 " if any(d.type==t for d in p.devices): break\n"
 "for d in p.devices: d.use=True\nprint('GPU',[(d.name,d.type,d.use) for d in p.devices])\n")
subprocess.run([BL,"-b","--python","/tmp/gpu_setup.py","--python",src,"--","anim"],
               env=env, cwd=work, check=True)
print("frames:", len(glob.glob(work+"/frames/*.png")))
