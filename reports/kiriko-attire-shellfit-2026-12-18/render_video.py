"""Kiriko shell-fit proof frames from saved blend. Workbench studio/texture
(Eevee CPU pathological under VM load; geometry/alpha identical).
12fps native frames, animation sampled at true time, no interpolation:
 0-5s orbit idle 360 | 5-7.67s walk x2 | 7.67-10.67s closeups bust/pelvis/boots
Usage: blender -b blend --python render_video.py -- START END
"""
import bpy, os, math, time, sys
from mathutils import Vector
ROOT=os.path.expanduser('~/workspace/3d-show-casting/kiriko-attire-shellfit')
FR=os.path.join(ROOT,'work','frames'); os.makedirs(FR,exist_ok=True)
sc=bpy.context.scene
sc.render.engine='BLENDER_WORKBENCH'
sh=sc.display.shading; sh.light='STUDIO'; sh.color_type='TEXTURE'; sh.show_cavity=True
try: sh.show_shadows=False
except Exception: pass
try: sc.display.render_aa='OFF'
except Exception: pass
for m in bpy.data.materials:
    try: m.blend_method='CLIP'; m.alpha_threshold=0.35
    except Exception: pass
for im in bpy.data.images:
    w,h=im.size
    if max(w,h)>1024:
        f=1024/max(w,h)
        try: im.scale(int(w*f),int(h*f))
        except Exception: pass
sc.render.resolution_x,sc.render.resolution_y=432,540
sc.render.resolution_percentage=100
arm=bpy.data.objects['Kiriko']
# render-only: hair/brows/lashes rigid to head bone, exact bind placement
if arm.animation_data: arm.animation_data.action=None
for pb in arm.pose.bones: pb.rotation_quaternion=(1,0,0,0); pb.location=(0,0,0)
bpy.context.view_layer.update()
for _name in ('Kiriko Hair Mesh','Kiriko Eyebrowns Mesh','Genesis 8 Female Eyelashes Mesh'):
    _o=bpy.data.objects.get(_name)
    if _o:
        for _m in list(_o.modifiers): _o.modifiers.remove(_m)
        _mw=_o.matrix_world.copy()
        _o.parent=arm; _o.parent_type='BONE'; _o.parent_bone='head'
        _o.matrix_parent_inverse=(arm.matrix_world@arm.pose.bones['head'].matrix).inverted()
        _o.matrix_basis=_mw
bpy.context.view_layer.update()
co=sc.camera; cam=co.data
if not arm.animation_data: arm.animation_data_create()
idle=bpy.data.actions['KirikoIdle_Kiriko']; walk=bpy.data.actions['KirikoWalk_Kiriko']
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
START=int(args[0]) if len(args)>0 else 1
END=int(args[1]) if len(args)>1 else 128
FPS=12.0
def setcam(loc,target,lens=50):
    cam.lens=lens; co.location=loc
    co.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def orbit(az_deg,r=3.25,h=1.12):
    a=math.radians(az_deg)
    return (r*math.sin(a),-r*math.cos(a),h)
t0=time.time()
for f in range(START,END+1):
    t=(f-1)/FPS
    if t<5.0:
        arm.animation_data.action=idle; sc.frame_set(int(t*24)%60+1)
        setcam(orbit(-30+360*t/5.0),(0,0,0.92))
    elif t<7.67:
        arm.animation_data.action=walk; sc.frame_set(int((t-5.0)*24)%32+1)
        u=(t-5.0)/2.67
        setcam(orbit(-28+108*u,3.1,1.05),(0,0,0.90))
    else:
        arm.animation_data.action=idle; sc.frame_set(int(t*24)%60+1)
        seg=min(2,int((t-7.67)/1.0)); u=((t-7.67)-seg*1.0)/1.0
        if seg==0:
            setcam((0.62-0.5*u,-1.18+0.12*u,1.42-0.08*u),(0,-0.04,1.24),55)
        elif seg==1:
            setcam((-0.72+0.55*u,-1.22,1.06-0.10*u),(0,0,0.94),55)
        else:
            setcam((0.78-0.6*u,-1.28+0.1*u,0.46-0.12*u),(0,0,0.32),55)
    bpy.context.view_layer.update()
    sc.render.filepath=os.path.join(FR,'f%04d.png'%f)
    bpy.ops.render.render(write_still=True)
    print('FRAME',f,'elapsed',round(time.time()-t0,1),flush=True)
print('VIDEO FRAMES DONE',START,END,round(time.time()-t0,1))
