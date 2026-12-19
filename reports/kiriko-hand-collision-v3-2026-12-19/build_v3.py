"""Kiriko collision v2.
Root cause of tears/holes: source Thea materials are OPAQUE; v1 render forced
alpha CLIP 0.35 on every material, punching holes wherever texture alpha was
low (fishnet back/inner thigh, top, boots). Fix: garments/body OPAQUE, only
hair/brows/lashes clip.
Geometry: bind-pose push-out to authored clearance (cup 11mm, tights 6mm,
boot shaft 9mm + widen), Laplacian-smoothed displacement, weight blur over
mesh edges (boots height-banded foot/shin) to stop crumpling/phasing in walk.
Hand-body collision (generic, Eirie-wide-hips too): per frame, hand/finger
verts vs evaluated pelvis/thigh/glute/abdomen BVH; penetrating hands rotate
forearm about elbow along surface normal so hand slides/pushes off hip/thigh
instead of phasing (UE/RAGE-style bone-capsule + mesh detection, simplified).
"""
import bpy, os, math, json, time
import numpy as np
from mathutils import Vector, Matrix, Quaternion
from mathutils.bvhtree import BVHTree

ROOT=os.path.expanduser('~/workspace/3d-show-casting/kiriko-hand-collision-v3')
WORK=os.path.join(ROOT,'work'); FR=os.path.join(WORK,'frames')
os.makedirs(FR,exist_ok=True)
T0=time.time()
def log(*a): print('[%6.1fs]'%(time.time()-T0),*a,flush=True)

sc=bpy.context.scene
arm=bpy.data.objects['Kiriko']; body=bpy.data.objects['Kiriko Mesh']
# bind pose
if arm.animation_data: arm.animation_data.action=None
for pb in arm.pose.bones:
    pb.rotation_quaternion=(1,0,0,0); pb.rotation_euler=(0,0,0); pb.location=(0,0,0); pb.scale=(1,1,1)
sc.frame_set(1); bpy.context.view_layer.update()

# --- material fix: opaque garments/body, clip only hair/brows/lashes ---
for m in bpy.data.materials:
    try:
        if any(k in m.name.lower() for k in ('hair','eyebrow','eyelash','lash','brow')):
            m.blend_method='CLIP'; m.alpha_threshold=0.35
        else:
            m.blend_method='OPAQUE'
    except Exception as e: log('mat',m.name,e)
log('materials opaque except hair/brows/lashes')

groups=[g.name for g in body.vertex_groups]
dom=[]
for v in body.data.vertices:
    dom.append(groups[max(v.groups,key=lambda e:e.weight).group] if v.groups else '')
bvs=[body.matrix_world@v.co for v in body.data.vertices]

REGION={'brassiere':('chest','abdomenupper','pectoral','breast','collar','shldrbend','necklower'),
 'tights':('hip','pelvis','abdomenlower','thigh','shin','glute'),
 'shoes':('shin','foot','toe','thightwist'),
 'l_wrist':('lforearm','lhand'),'r_wrist':('rforearm','rhand')}
CLEAR={'brassiere':0.011,'tights':0.006,'shoes':0.014,'l_wrist':0.004,'r_wrist':0.004}
def region_bvh(slot):
    keys=REGION[slot]; polys=[]
    for p in body.data.polygons:
        if all(any(k in dom[vi].lower() for k in keys) for vi in p.vertices):
            polys.append(tuple(p.vertices))
    return BVHTree.FromPolygons([tuple(p) for p in bvs],polys,all_triangles=False)

stats={}
for o in (list(sc.objects) if os.environ.get('REPAIR','1')=='1' else []):
    if not o.name.startswith('Kiriko_Thea_'): continue
    slot=o.name.replace('Kiriko_Thea_','')
    bvh=region_bvh(slot); cmin=CLEAR[slot]
    pts=[o.matrix_world@v.co for v in o.data.vertices]
    # boots: widen shaft outward from leg axis so inner calf is covered
    if slot=='shoes':
        pts=[Vector((p.x*1.10 if p.z>0.22 else p.x,(p.y+0.012) if (p.z>0.22 and p.y>0) else p.y,p.z)) for p in pts]  # widen + back-calf clearance: fishnet/boot back hole fix
    adj=[[] for _ in pts]
    for e in o.data.edges:
        a,b=e.vertices; adj[a].append(b); adj[b].append(a)
    def signed(p):
        loc,norm,idx,dist=bvh.find_nearest(p)
        if loc is None: return None,None,None
        return Vector(loc),Vector(norm),(p-Vector(loc)).dot(Vector(norm))
    for it in range(4):
        disp=[]
        for p in pts:
            loc,norm,sd=signed(p)
            if sd is None or sd>=cmin: disp.append(Vector((0,0,0)))
            elif slot=='shoes' and p.z<0.10 and sd>-0.002: disp.append(Vector((0,0,0)))  # sole
            else: disp.append(norm*(cmin-sd))
        for _ in range(3):  # smooth displacement: no crumple spikes
            disp=[d*0.5+(sum((disp[j] for j in adj[i]),Vector((0,0,0)))/len(adj[i]))*0.5 if adj[i] else d
                  for i,d in enumerate(disp)]
        pts=[p+d for p,d in zip(pts,disp)]
    # final exact floor for remaining penetrators (small, smoothed after)
    for i,p in enumerate(pts):
        loc,norm,sd=signed(p)
        if sd is not None and sd<0.001 and not (slot=='shoes' and p.z<0.10):
            pts[i]=loc+norm*max(cmin*0.7,0.003)
    inv=o.matrix_world.inverted()
    for v,p in zip(o.data.vertices,pts): v.co=inv@p
    o.data.update()
    clears=sorted(sd for sd in (signed(p)[2] for p in pts) if sd is not None)
    stats[slot]=dict(verts=len(pts),pen=sum(1 for c in clears if c<-0.0005),
        min_mm=round(clears[0]*1000,2),med_mm=round(clears[len(clears)//2]*1000,2))
    log('REPAIR',slot,stats[slot])
    # weight blur over edges -> no crumple at bone boundaries
    gnames=[g.name for g in o.vertex_groups]
    W=np.zeros((len(pts),len(gnames)),dtype=np.float32)
    for v in o.data.vertices:
        for e in v.groups: W[v.index,e.group]=e.weight
    if slot=='shoes':
        # height-band: foot/toe below ankle, shin above, narrow blend
        for i,p in enumerate(pts):
            t=max(0.0,min(1.0,(p.z-0.14)/0.10))
            for j,gn in enumerate(gnames):
                gl=gn.lower()
                if any(k in gl for k in ('foot','toe')): W[i,j]*=(1-t)
                elif 'shin' in gl: W[i,j]*=t
                elif 'thigh' in gl: W[i,j]*=0.15*t
    for _ in range(6):
        Wn=W.copy()
        for i in range(len(pts)):
            if adj[i]: Wn[i]=W[i]*0.55+W[adj[i]].mean(axis=0)*0.45
        W=Wn
    W/=np.maximum(W.sum(axis=1,keepdims=True),1e-6)
    for j,g in enumerate(o.vertex_groups):
        idx=[i for i in range(len(pts)) if W[i,j]>0.003]
        if idx:
            for i in idx: g.add([i],float(W[i,j]),'REPLACE')
    log(slot,'weights blurred, groups',len(gnames))

if os.environ.get('REPAIR','1')=='1':
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WORK,'kiriko-v3-repaired.blend'))
    log('repaired blend saved')
# --- hand-body collision v3: exact-mesh, slide-not-lift (see module) ---
import sys
sys.path.insert(0, WORK)
from hand_body_collision import HandBodyCollision
solver = HandBodyCollision(arm, body)
log('solver bones', solver.bones, 'hand verts', {k: len(v) for k, v in solver.hand_idx.items()})

# render setup (Workbench, opaque garments now)
sc.render.engine='BLENDER_WORKBENCH'
sh=sc.display.shading; sh.light='STUDIO'; sh.color_type='TEXTURE'; sh.show_cavity=False
try: sh.show_shadows=False
except Exception: pass
try: sc.display.render_aa='OFF'
except Exception: pass
sc.render.resolution_x,sc.render.resolution_y=360,450
for _im in bpy.data.images:
    _w,_h=_im.size
    if max(_w,_h)>1024:
        _f=1024/max(_w,_h)
        try: _im.scale(int(_w*_f),int(_h*_f))
        except Exception: pass
sc.render.resolution_percentage=100
# hair rigid to head (exact bind), as v1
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
def setcam(loc,target,lens=50):
    cam.lens=lens; co.location=loc
    co.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def orbit(az,r=3.25,h=1.12):
    a=math.radians(az); return (r*math.sin(a),-r*math.cos(a),h)

if not arm.animation_data: arm.animation_data_create()
idle=bpy.data.actions['KirikoIdle_Kiriko']; walk=bpy.data.actions['KirikoWalk_Kiriko']
FPS=12.0; N=72  # 6s
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
START=int(args[0]) if len(args)>0 else 1
END=int(args[1]) if len(args)>1 else N
solve_log=[]
for f in range(START,END+1):
    t=(f-1)/FPS
    if t<2.0:  # idle, hands/hips close front orbit
        arm.animation_data.action=idle; sc.frame_set(int(t*24)%60+1)
        u=t/2.0; setcam(orbit(-42+84*u,2.15,1.02),(0,0,0.92))
    elif t<3.5:  # walk side/full
        arm.animation_data.action=walk; sc.frame_set(int((t-2.0)*24)%32+1)
        u=(t-2.0)/1.5; setcam(orbit(-70+110*u,3.0,1.02),(0,0,0.90))
    elif t<5.0:  # back fishnet + boots closeup (the named hole)
        arm.animation_data.action=walk; sc.frame_set(int((t-3.5)*24)%32+1)
        u=(t-3.5)/1.5
        setcam((0.55-0.9*u,1.35,0.95-0.5*u),(0,0,0.68-0.32*u),55)
    else:  # idle full front
        arm.animation_data.action=idle; sc.frame_set(int(t*24)%60+1)
        setcam(orbit(-18+36*(t-5.0),3.25,1.12),(0,0,0.92))
    bpy.context.view_layer.update()
    for _o in sc.objects:
        if _o not in (arm, body): _o.hide_viewport=True
    log('solving',f); r=solver.solve_frame(); log('solved',f)
    for _o in sc.objects: _o.hide_viewport=False
    solve_log.append(dict(frame=f,**r))
    sc.render.filepath=os.path.join(FR,'f%04d.png'%f)
    bpy.ops.render.render(write_still=True); log('rendered',f)
    log('FRAME',f,r)
json.dump(dict(repair=stats,solve=solve_log),open(os.path.join(WORK,'v3_stats_%d_%d.json'%(START,END)),'w'),indent=1)
log('solve chunk',START,END,'frames',len(solve_log))
# save repaired blend (bind pose, opaque materials)
arm.animation_data.action=None
for pb in arm.pose.bones:
    pb.rotation_quaternion=(1,0,0,0); pb.location=(0,0,0)
sc.frame_set(1)
try: bpy.ops.file.pack_all()
except Exception as e: log('pack',e)
bpy.ops.wm.save_as_mainfile if START==1 else (lambda **k: None)(filepath=os.path.join(WORK,'kiriko-hand-collision-v3.blend'))
log('DONE')
