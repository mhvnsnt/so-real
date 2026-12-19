"""Kiriko attire shell-fit: actual WWE 2K26 Thea Hail parts (brassiere, tights,
shoes/boots, wristbands) fitted onto Kiriko's tattooed body as a shell of her
own surface. Method (permanent clothing-fit law, fixing fit26 defects):
 - landmark z-warp + slice-profile warp (source part envelope -> her envelope)
 - exact-mesh collision solve vs region-restricted body BVH: every garment
   vertex projected to authored clearance along body normal (pull-in floating
   gaps AND push-out penetration; boots included, fit26 never snapped shoes)
 - displacement smoothing + face-centroid penetration push-out iterations
 - weights blended from nearest body verts of same region (same skeleton)
 - body whole underneath (NO body-hide deletion), hair/tattoos untouched
 - clearance measured in bind pose AND mid-idle / mid-walk evaluated pose
"""
import bpy, os, math, json, time
import numpy as np
from mathutils import Vector
from mathutils.kdtree import KDTree
from mathutils.bvhtree import BVHTree
import bmesh

ROOT = os.path.expanduser('~/workspace/3d-show-casting/kiriko-attire-shellfit')
WORK = os.path.join(ROOT, 'work'); os.makedirs(WORK, exist_ok=True)
PARTS = os.path.expanduser('~/workspace/xxxsl-2k-cas-decode/parts')
T0 = time.time()
def log(*a): print('[%6.1fs]' % (time.time()-T0), *a, flush=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.view_settings.view_transform = 'AgX'
sc.view_settings.look = 'AgX - Medium High Contrast'
sc.world = bpy.data.worlds.new('W'); sc.world.use_nodes = True
bg = sc.world.node_tree.nodes['Background']
bg.inputs[0].default_value = (0.045, 0.05, 0.065, 1); bg.inputs[1].default_value = 0.4
sc.eevee.taa_render_samples = 1
sc.eevee.use_soft_shadows = False
try:
    sc.eevee.use_shadow=False
except Exception: pass
cam = bpy.data.cameras.new('C'); cam.lens = 50
co = bpy.data.objects.new('C', cam); sc.collection.objects.link(co); sc.camera = co
for loc, e in [((-2.4,-3,3),600),((2.4,-3,2),420),((0,2.6,3),380),((0,-3,0.4),170),((-2,1.5,1.2),200)]:
    ld = bpy.data.lights.new('L','AREA'); ld.energy = e; ld.shape='DISK'; ld.size=2.0
    lo = bpy.data.objects.new('L', ld); sc.collection.objects.link(lo); lo.location = loc
    lo.rotation_euler = (Vector((0,0,1.0))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
# ground disc
bpy.ops.mesh.primitive_circle_add(vertices=48, radius=1.15, fill_type='NGON', location=(0,0,0.001))
gnd = bpy.context.object; gnd.name='Ground'
gm = bpy.data.materials.new('GroundMat'); gm.use_nodes=True
gm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.16,0.17,0.20,1)
gm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.9
gnd.data.materials.append(gm)

def imp(path, prefix):
    before = set(bpy.context.scene.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.context.scene.objects if o not in before]
    for o in new: o.name = prefix + o.name
    bpy.context.view_layer.update(); return new

girl = imp(os.path.expanduser('~/workspace/3d-show-casting/ryusan-megami-fix/kiriko-tattooed.glb'), '')
body = bpy.data.objects['Kiriko Mesh']
arm = body.find_armature()
log('body', body.name, len(body.data.vertices), 'arm', arm.name, len(arm.data.bones))
log('arm bones', [b.name for b in arm.data.bones if any(k in b.name.lower() for k in ('fore','elbow','shldr','hand','collar'))][:14])
for a in bpy.data.actions:
    hip = [fc for fc in a.fcurves if 'hip' in fc.data_path.lower() and 'location' in fc.data_path]
    rng = [(round(min(k.co[1] for k in fc.keyframe_points),3), round(max(k.co[1] for k in fc.keyframe_points),3)) for fc in hip]
    log('action', a.name, 'frames', a.frame_range[:], 'hip loc ranges', rng)
# bind pose for fitting: clear pose, keep actions for later
if arm.animation_data: arm.animation_data.action = None
for pb in arm.pose.bones:
    pb.rotation_quaternion=(1,0,0,0); pb.rotation_euler=(0,0,0); pb.location=(0,0,0); pb.scale=(1,1,1)
bpy.context.view_layer.update()

bvs = [body.matrix_world @ v.co for v in body.data.vertices]
groups = [g.name for g in body.vertex_groups]
dom = []
for v in body.data.vertices:
    dom.append(groups[max(v.groups, key=lambda e:e.weight).group] if v.groups else '')
from collections import Counter
log('dom groups', Counter(dom).most_common(18))
log('body bbox', [round(min(v[i] for v in bvs),3) for i in range(3)], [round(max(v[i] for v in bvs),3) for i in range(3)])

def bone(name):
    b = arm.data.bones.get(name)
    return arm.matrix_world @ b.head_local if b else None
# landmarks: source Thea (measured in fit26) -> Kiriko (her bones)
S = dict(ankle=0.14,knee=0.58,hip=0.98,pelvis=1.10,chest=1.42,shoulder=1.55,neck=1.64,head=1.76,headtop=1.95)
D = dict(ankle=bone('lFoot').z, knee=bone('lShin').z, hip=bone('lThighBend').z, pelvis=bone('hip').z,
         chest=bone('chestUpper').z, shoulder=bone('lShldrBend').z, neck=bone('neckLower').z,
         head=bone('head').z, headtop=max(v.z for v in bvs if abs(v.x)<0.09))
log('landmarks D', {k:round(v,3) for k,v in D.items()})
zw = [(0.0,0.002)] + [(S[k],D[k]) for k in ('ankle','knee','hip','pelvis','chest','shoulder','neck','head','headtop')]
def zwarp(z):
    if z <= zw[0][0]:
        (x0,y0),(x1,y1)=zw[0],zw[1]; return y0+(z-x0)*(y1-y0)/(x1-x0)
    for (x0,y0),(x1,y1) in zip(zw,zw[1:]):
        if z <= x1: return y0+(z-x0)*(y1-y0)/(x1-x0)
    (x0,y0),(x1,y1)=zw[-2],zw[-1]; return y1+(z-x1)*(y1-y0)/(x1-x0)

TORSO_LEG = ('hip','pelvis','abdomen','chest','thigh','shin','foot','toe','glute','pectoral','breast')
def slice_prof(pts, zmax=1.7):
    out={}; z=0.0
    while z < zmax:
        sel=[p for p in pts if abs(p.z-(z+0.025))<0.04]
        if len(sel)>20:
            xs=sorted(abs(p.x) for p in sel); ys=sorted(p.y for p in sel)
            out[round(z+0.025,3)]=(xs[int(0.995*len(xs))-1], ys[int(0.005*len(ys))], ys[int(0.995*len(ys))-1])
        z+=0.05
    ks=sorted(out)
    sm={}
    for i,k in enumerate(ks):
        nb=[out[ks[j]] for j in range(max(0,i-1),min(len(ks),i+2))]
        sm[k]=tuple(sum(v[c] for v in nb)/len(nb) for c in range(3))
    return sm
def prof_at(prof,z):
    ks=sorted(prof)
    if z<=ks[0]: return prof[ks[0]]
    if z>=ks[-1]: return prof[ks[-1]]
    for a,b in zip(ks,ks[1:]):
        if a<=z<=b:
            t=(z-a)/(b-a); return tuple(prof[a][i]+t*(prof[b][i]-prof[a][i]) for i in range(3))

keep=[p for i,p in enumerate(bvs) if any(k in dom[i].lower() for k in TORSO_LEG)]
tgt_prof=slice_prof(keep)
log('tgt prof', {k:[round(x,3) for x in v] for k,v in list(tgt_prof.items())[::4]})

SLOTS=[('thea-hail-2k26-brassiere.glb','brassiere',0.007,0.020),
       ('thea-hail-2k26-tights.glb','tights',0.0035,0.009),
       ('thea-hail-2k26-shoes.glb','shoes',0.003,0.010),
       ('thea-hail-2k26-l_wrist.glb','l_wrist',0.004,0.011),
       ('thea-hail-2k26-r_wrist.glb','r_wrist',0.004,0.011)]
REGION={
 'brassiere':('chest','abdomenupper','pectoral','breast','collar','shldrbend','necklower'),
 'tights':('hip','pelvis','abdomenlower','thigh','shin','glute'),
 'shoes':('shin','foot','toe','thightwist'),
 'l_wrist':('lforearm','lhand','lshldrtwist'),
 'r_wrist':('rforearm','rhand','rshldrtwist'),
}
def region_bvh(slot):
    keys=REGION[slot]
    polys=[]; 
    for p in body.data.polygons:
        if all(any(k in dom[vi].lower() for k in keys) for vi in p.vertices):
            polys.append(tuple(p.vertices))
    log(slot,'region polys',len(polys))
    return BVHTree.FromPolygons([tuple(p) for p in bvs], polys, all_triangles=False), polys
def region_kd(slot):
    keys=REGION[slot]
    idx=[i for i in range(len(bvs)) if any(k in dom[i].lower() for k in keys)]
    kd=KDTree(len(idx))
    for j,i in enumerate(idx): kd.insert(bvs[i], i)
    kd.balance(); return kd

part_objs=[]
for fname,slot,cmin,cmax in SLOTS:
    for o in imp(os.path.join(PARTS,fname),'26_'):
        if o.type=='MESH':
            o['slot']=slot; o['cmin']=cmin; o['cmax']=cmax; part_objs.append(o)
        else:
            bpy.data.objects.remove(o,do_unlink=True)
log('parts',[(o['slot'],len(o.data.vertices)) for o in part_objs])

def eval_verts(o):
    dg=bpy.context.evaluated_depsgraph_get(); eo=o.evaluated_get(dg)
    em=eo.to_mesh(); ws=[eo.matrix_world@v.co for v in em.vertices]; eo.to_mesh_clear(); return ws

src_pts=[]
for o in part_objs:
    if o['slot'] in ('tights','brassiere'): src_pts+=eval_verts(o)
xs=sorted(p.x for p in src_pts if abs(p.x)<0.3)
xoff=-(xs[len(xs)//20]+xs[19*len(xs)//20])/2.0
src_prof=slice_prof([Vector((p.x+xoff,p.y,p.z)) for p in src_pts],1.65)
log('src xoff',round(xoff,4))

# arm anchors for wristbands
def arm_anchor(side):
    sh=bone(side+'ShldrBend'); hd=bone(side+'Hand')
    el=None
    for cand in (side+'ForearmBend',side+'Forearm',side+'Elbow'):
        el=bone(cand)
        if el: break
    if el is None: el=sh+(hd-sh)*0.52
    log('arm',side,'sh',[round(x,3) for x in sh],'el',[round(x,3) for x in el],'hd',[round(x,3) for x in hd])
    return sh,el,hd
ARMS={'l':arm_anchor('l'),'r':arm_anchor('r')}

stats={}
for o in part_objs:
    slot=o['slot']; cmin=o['cmin']; cmax=o['cmax']
    # densify 1x so faces cannot cut through convex body between verts
    bm=bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.subdivide_edges(bm, edges=list(bm.edges), cuts=1, use_grid_fill=True)
    bm.to_mesh(o.data); bm.free()
    ws=[Vector((p.x+xoff,p.y,p.z)) for p in eval_verts(o)]
    centroid=sum(ws,Vector((0,0,0)))/len(ws)
    new=[]
    bra_off=0.0; apex_z=1.316
    if slot=='brassiere':
        apex=[bvs[i] for i in range(len(bvs)) if any(k in dom[i].lower() for k in ('breast','areola','nipple')) and bvs[i].y<-0.15]
        apex_z=sum(p.z for p in apex)/max(len(apex),1)
        cup=[p for p in ws if 1.30<p.z<1.54 and p.y<-0.06]
        cup_z=zwarp(sum(p.z for p in cup)/max(len(cup),1))
        bra_off=apex_z-cup_z-0.045
        log('BRASSIERE apex_z',round(apex_z,3),'cup_z_warped',round(cup_z,3),'offset',round(bra_off,3),'apex verts',len(apex))
    for p in ws:
        z2=zwarp(p.z)
        if slot=='shoes':
            sgn=1 if p.x>=0 else -1
            new.append(Vector((sgn*0.185+(p.x-sgn*0.125)*1.45,-0.03+(p.y+0.032)*1.15,z2)))
            continue
        shw,sf,sb=prof_at(src_prof,min(max(p.z,0.05),1.42))
        dhw,df,db=prof_at(tgt_prof,min(max(z2,0.05),1.55))
        sx=max(0.6,min(2.6,dhw/max(shw,1e-4)))
        sy=max(0.6,min(2.6,max(db-df,1e-4)/max(sb-sf,1e-4)))
        xx=p.x*sx
        if slot=='brassiere':
            z2+=bra_off*max(0.0,min(1.0,(1.52-z2)/0.28))
            w=max(0.0,min(1.0,(1.46-z2)/0.20))
            z2=apex_z+(z2-apex_z)*(1+0.45*w)
            xx*=1+0.22*w
        new.append(Vector((xx,(df+db)/2+(p.y-(sf+sb)/2)*sy,z2)))
    if slot in ('l_wrist','r_wrist'):
        side=slot[0]; sh,el,hd=ARMS[side]
        # principal axis of source band -> align to her forearm axis
        arr=np.array([tuple(p-centroid) for p in ws])
        cov=arr.T@arr; evals,evecs=np.linalg.eigh(cov)
        axis=Vector(tuple(evecs[:,-1])).normalized()
        fdir=(hd-el).normalized()
        if axis.dot(fdir)<0: axis=-axis
        q=axis.rotation_difference(fdir)
        dst=el+(hd-el)*0.82
        new=[dst+q@((p-centroid)*1.18) for p in ws]
    # ---- exact-mesh shell solve ----
    bvh,_=region_bvh(slot)
    adj=[[] for _ in new]
    for e in o.data.edges:
        a,b=e.vertices; adj[a].append(b); adj[b].append(a)
    def signed(p):
        loc,norm,idx,dist=bvh.find_nearest(p)
        if loc is None: return None,None,None
        return Vector(loc),Vector(norm),(p-Vector(loc)).dot(Vector(norm))
    # authored target clearance per vert from warped detail, clamped to band
    target=[]
    for i,p in enumerate(new):
        loc,norm,sd=signed(p)
        if sd is None: target.append(cmin); continue
        if slot=='shoes' and p.z<0.24:
            target.append(max(sd,cmin))          # foot box/sole: push-out only
        elif sd>{'brassiere':0.095,'shoes':0.13}.get(slot,0.055) and not (slot=='tights' and p.z>1.02 and sd<=0.12):
            target.append(sd)                    # strap/bridge in air: keep authored stand-off
        else:
            target.append(max(cmin,min(cmax,sd)))
    keep=[False]*len(new)
    for i,p in enumerate(new):
        loc,norm,sd=signed(p)
        if sd is not None and sd>=cmin and target[i]>=sd-1e-4: keep[i]=True
    for it in range(5):
        disp=[]
        for i,p in enumerate(new):
            if keep[i]: disp.append(Vector((0,0,0))); continue
            loc,norm,sd=signed(p)
            if loc is None: disp.append(Vector((0,0,0))); continue
            want=loc+norm*target[i]
            f=1.0 if sd<cmin else 0.75
            disp.append((want-p)*f)
        for _ in range(2):  # smooth displacement field, not positions
            disp=[d*0.55+(sum((disp[j] for j in adj[i]),Vector((0,0,0)))/len(adj[i]))*0.45 if adj[i] else d
                  for i,d in enumerate(disp)]
        disp=[Vector((0,0,0)) if keep[i] else d for i,d in enumerate(disp)]
        new=[p+d for p,d in zip(new,disp)]
    # face-centroid / edge-midpoint penetration push-out
    polys=[tuple(p.vertices) for p in o.data.polygons]
    for it in range(3):
        push=[Vector((0,0,0)) for _ in new]; cnt=[0]*len(new); worst=0.0
        samples=[]
        for f in polys:
            c=sum((new[i] for i in f),Vector((0,0,0)))/len(f); samples.append((c,f))
            for a,b in zip(f,f[1:]+f[:1]): samples.append(((new[a]+new[b])/2,(a,b)))
        for p,verts_ in samples:
            loc,norm,sd=signed(p)
            if sd is not None and -0.02<sd<cmin*0.8:
                d=norm*(cmin-sd); worst=max(worst,cmin-sd)
                for i in verts_: push[i]+=d; cnt[i]+=1
        if worst<=0: break
        new=[p+(push[i]/cnt[i] if cnt[i] else Vector((0,0,0))) for i,p in enumerate(new)]
        log(slot,'centroid push iter',it,'worst mm',round(worst*1000,2))
    # final exact projection for any vert still inside authored band floor
    for i,p in enumerate(new):
        loc,norm,sd=signed(p)
        if sd is not None and sd<cmin:
            new[i]=loc+norm*cmin
    for v,co_ in zip(o.data.vertices,new): v.co=co_
    for m in list(o.modifiers): o.modifiers.remove(m)
    o.parent=None; o.matrix_world.identity(); o.data.update()
    o.name='Kiriko_Thea_'+slot
    # clearance stats (verts + face centroids)
    clears=sorted(sd for sd in (signed(p)[2] for p in new) if sd is not None)
    cents=[]
    for f in polys:
        c=sum((new[i] for i in f),Vector((0,0,0)))/len(f)
        sd=signed(c)[2]
        if sd is not None: cents.append(sd)
    cents.sort()
    def pct(a,q): return round(a[min(len(a)-1,int(q*len(a)))]*1000,2)
    stats[slot]=dict(verts=len(new),faces=len(polys),
        vert_pen=sum(1 for c in clears if c<-0.0005),
        vert_min_mm=pct(clears,0),vert_p5_mm=pct(clears,0.05),vert_med_mm=pct(clears,0.5),
        vert_p95_mm=pct(clears,0.95),vert_max_mm=pct(clears,0.999),
        cent_pen=sum(1 for c in cents if c<-0.0005),cent_min_mm=pct(cents,0),cent_med_mm=pct(cents,0.5))
    log('FIT',slot,stats[slot])
    # weights: inverse-distance blend of 6 nearest region body verts
    kd=region_kd(slot)
    for g in list(o.vertex_groups): o.vertex_groups.remove(g)
    vg={}
    for vi,p in enumerate(new):
        acc={}
        for co_,idx,dist in kd.find_n(p,4):
            w=1.0/max(dist,0.002)**2
            for e in body.data.vertices[idx].groups:
                acc[groups[e.group]]=acc.get(groups[e.group],0.0)+w*e.weight
        top=sorted(acc.items(),key=lambda kv:-kv[1])[:4]
        tot=sum(v for _,v in top) or 1.0
        for name,val in top:
            if name not in vg: vg[name]=o.vertex_groups.new(name=name)
            vg[name].add([vi],val/tot,'REPLACE')
    mod=o.modifiers.new('Armature','ARMATURE'); mod.object=arm
    log(slot,'weights done groups',len(vg))

# ---- animated clearance check (idle mid, walk mid) ----
def posed_clearance(action_name, frame):
    act=bpy.data.actions.get(action_name)
    if not act: return None
    if not arm.animation_data: arm.animation_data_create()
    arm.animation_data.action=act
    sc.frame_set(frame); bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    eb=body.evaluated_get(dg); em=eb.to_mesh()
    ev=[eb.matrix_world@v.co for v in em.vertices]
    polys=[tuple(p.vertices) for p in em.polygons]; eb.to_mesh_clear()
    bvh=BVHTree.FromPolygons([tuple(p) for p in ev],polys,all_triangles=False)
    out={}
    for o in part_objs:
        eo=o.evaluated_get(dg); gm2=eo.to_mesh()
        gv=[eo.matrix_world@v.co for v in gm2.vertices]; eo.to_mesh_clear()
        sds=[]
        for p in gv:
            loc,norm,idx,dist=bvh.find_nearest(p)
            if loc is not None: sds.append((p-Vector(loc)).dot(Vector(norm)))
        sds.sort()
        penpts=[p for p in gv if (lambda r: r[0] is not None and (p-Vector(r[0])).dot(Vector(r[1]))<-0.0005)(bvh.find_nearest(p))]
        out[o['slot']]=dict(pen=sum(1 for s in sds if s<-0.0005),verts=len(sds),
                            min_mm=round(sds[0]*1000,2),med_mm=round(sds[len(sds)//2]*1000,2),
                            pen_bbox=([round(min(p[i] for p in penpts),2) for i in range(3)],
                                      [round(max(p[i] for p in penpts),2) for i in range(3)]) if penpts else None)
    arm.animation_data.action=None
    for pb in arm.pose.bones:
        pb.rotation_quaternion=(1,0,0,0); pb.rotation_euler=(0,0,0); pb.location=(0,0,0); pb.scale=(1,1,1)
    sc.frame_set(1); bpy.context.view_layer.update()
    return out
anim_stats={}
for an,fr in [('KirikoIdle_Kiriko',30),('KirikoIdle_Kiriko',55),('KirikoWalk_Kiriko',8),('KirikoWalk_Kiriko',20)]:
    r=posed_clearance(an,fr); anim_stats[f'{an}@{fr}']=r; log('POSED',an,fr,r)

json.dump(dict(bind=stats,posed=anim_stats,landmarks={k:round(v,3) for k,v in D.items()}),
          open(os.path.join(WORK,'fit_stats.json'),'w'),indent=1)

try:
    bpy.ops.file.pack_all(); log('packed')
except Exception as e:
    log('pack failed',e)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WORK,'kiriko-attire-shellfit.blend'))
log('SAVED blend')
# ---- stills ----
sc.render.engine='BLENDER_WORKBENCH'
_sh=sc.display.shading; _sh.light='STUDIO'; _sh.color_type='TEXTURE'; _sh.show_cavity=True
try: _sh.show_shadows=False
except Exception: pass
try: sc.display.render_aa='OFF'
except Exception: pass
for _m in bpy.data.materials:
    try: _m.blend_method='CLIP'; _m.alpha_threshold=0.35
    except Exception: pass
for _im in bpy.data.images:
    _w,_h=_im.size
    if max(_w,_h)>1024:
        _f=1024/max(_w,_h)
        try: _im.scale(int(_w*_f),int(_h*_f))
        except Exception: pass
def shoot(name,loc,target,res=(540,675),lens=50):
    cam.lens=lens; co.location=loc
    co.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.render.resolution_x,sc.render.resolution_y=res
    sc.render.filepath=os.path.join(WORK,name)
    t=time.time(); bpy.ops.render.render(write_still=True)
    log('RENDER',name,round(time.time()-t,1),'s')
shoot('still-front.png',(0,-3.4,1.05),(0,0,0.95))
shoot('still-side.png',(3.4,0,1.05),(0,0,0.95))
shoot('still-back.png',(0,3.4,1.05),(0,0,0.95))
shoot('still-bust.png',(0.55,-1.15,1.45),(0,-0.05,1.32),lens=55)
shoot('still-pelvis.png',(0.7,-1.25,1.05),(0,0,0.98),lens=55)
shoot('still-boots.png',(0.75,-1.3,0.42),(0,0,0.34),lens=55)
shoot('still-wrist.png',(1.15,-0.85,1.12),(0.42,-0.02,1.08),lens=60)

