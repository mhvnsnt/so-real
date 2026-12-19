import bpy, os, math, json
from mathutils import Vector
from mathutils.kdtree import KDTree
import sys
def print(*a,**k):
    k['flush']=True; __builtins__['print'](*a,**k) if isinstance(__builtins__,dict) else __builtins__.print(*a,**k)
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(p):
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.expanduser(p))
    return [o for o in bpy.data.objects if o not in b]
body=imp('~/workspace/3d-show-ep1/models/Adri-served.glb')
hair=imp('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-hair1.glb')
for o in bpy.data.objects:
    if o.animation_data:
        o.animation_data.action=None
        for tr in list(o.animation_data.nla_tracks): o.animation_data.nla_tracks.remove(tr)
    if o.type=='ARMATURE':
        for pb in o.pose.bones:
            pb.location=(0,0,0); pb.rotation_mode='QUATERNION'; pb.rotation_quaternion=(1,0,0,0); pb.scale=(1,1,1)
bm=[o for o in body if o.type=='MESH'][0]
hm=[o for o in hair if o.type=='MESH'][0]
print('BODY groups',[g.name for g in bm.vertex_groups if 'head' in g.name.lower() or 'spine.00' in g.name])
print('HAIR groups',[g.name for g in hm.vertex_groups][:20],len(hm.vertex_groups))
bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
bev=bm.evaluated_get(dg); hev=hm.evaluated_get(dg)
bv=[bev.matrix_world@v.co for v in bev.data.vertices]
hv=[hev.matrix_world@v.co for v in hev.data.vertices]
print('counts',len(bv),len(hv))
# body head/scalp by geometry: top region, narrow x, plausible y
head=[v for v in bv if v.z>1.50 and abs(v.x)<0.13 and -0.16<v.y<0.16]
scalp=[v for v in head if v.z>1.63 and v.y<0.10]
print('head',len(head),'scalp',len(scalp))
for name,vs in [('head',head),('scalp',scalp),('hair',hv)]:
    print(name,'bbox',[round(min(v[i] for v in vs),4) for i in range(3)],[round(max(v[i] for v in vs),4) for i in range(3)],'ctr',[round(sum(v[i] for v in vs)/len(vs),4) for i in range(3)])
# hair roots: original mesh verts weighted to 'head' group, raw world coords
hg=hm.vertex_groups.get('head')
roots=[]
if hg:
    for v in hm.data.vertices:
        if any(g.group==hg.index and g.weight>0.5 for g in v.groups):
            roots.append(hm.matrix_world@v.co)
print('roots',len(roots))
if roots:
    print('roots bbox',[round(min(v[i] for v in roots),4) for i in range(3)],[round(max(v[i] for v in roots),4) for i in range(3)],'ctr',[round(sum(v[i] for v in roots)/len(roots),4) for i in range(3)])
# ICP translation: roots -> scalp surface nearest, robust trimmed
# scalp subsample for speed
S=scalp[::max(1,len(scalp)//3000)]
_kd=KDTree(len(S))
for i,q in enumerate(S): _kd.insert(q,i)
_kd.balance()
def nearest(p):
    co,idx,d=_kd.find(p); return Vector(co)
def metrics(off):
    # scalp coverage: sampled scalp pts nearest hair (subsampled hair)
    H=[v+off for v in hv[::27]]
    kd=KDTree(len(H))
    for i,h in enumerate(H): kd.insert(h,i)
    kd.balance(); ds=[]
    for v in scalp[::max(1,len(scalp)//180)]:
        ds.append(kd.find(v)[2])
    ds.sort()
    front=[v+off for v in hv if abs(v.x)<0.035 and v.z>1.58]
    top=[v+off for v in hv if v.z>1.70 and abs(v.x)<0.16]
    return dict(med_mm=round(1000*ds[len(ds)//2],1),p90_mm=round(1000*ds[int(len(ds)*.9)],1),
                front_y=round(min(v.y for v in front),4) if front else None,
                top_ctr=[round(sum(v[i] for v in top)/len(top),4) for i in range(3)] if top else None)
print('METRICS zero',metrics(Vector((0,0,0))))
off=Vector((0,0,0))
for it in range(30):
    pairs=[]
    for r in roots:
        q=nearest(r+off); pairs.append(((r+off-q).length,q-r))
    pairs.sort(key=lambda x:x[0]); keep=pairs[:int(len(pairs)*0.7)]
    target=sum((d for _,d in keep),Vector((0,0,0)))/len(keep)
    delta=target-off; off=target
    print('ICP',it,'off',[round(x,4) for x in off],'med_mm',round(1000*pairs[len(pairs)//2][0],1))
    if delta.length<0.0005: break
print('METRICS icp',metrics(off))
# grid refine around icp optimizing coverage p90+med, penalize front too far forward (<-0.13) / top center dx
best=None
for dx in [i*0.01 for i in range(-4,5)]:
 for dy in [i*0.01 for i in range(-6,5)]:
  for dz in [i*0.01 for i in range(-4,5)]:
    o=off+Vector((dx,dy,dz)); m=metrics(o)
    score=m['med_mm']+m['p90_mm']+abs(m['top_ctr'][0])*400+max(0,(-0.125-m['front_y']))*600+max(0,(m['front_y']+0.055))*600
    if best is None or score<best[0]: best=(score,o,m)
print('BEST score',round(best[0],1),'off',[round(x,4) for x in best[1]],best[2])
json.dump({'icp':list(off),'best':list(best[1]),'metrics':best[2]},open(os.path.expanduser('~/workspace/3d-show-casting/adri-hair-source-v3/work/fit.json'),'w'),indent=1)
