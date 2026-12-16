"""Sparse bikini cut options on Pond, permanent shell-fit method.
Each cut = region definition on the model's own morphed surface; shell offset
along normals, exact weights + shape keys copied, body-hide underneath,
surface-following straps. Perfect fitfix bottom is set 1, unchanged params.
Variants are ADDITIONAL options, nothing replaced."""
import bpy, math, json, os
from mathutils import Vector
from mathutils.bvhtree import BVHTree

SRC='/home/hatch/workspace/3d-show-casting/pond-bikini-fitfix/work/pond-bikini-fitfix.blend'
OUTDIR='/home/hatch/workspace/3d-show-casting/pond-bikini-options'
bpy.ops.wm.open_mainfile(filepath=SRC)
body=bpy.data.objects['tsuyu']; rig=bpy.data.objects['tsuyu rig']
# strip existing bikini shells/straps/hide (rebuilt per variant)
for o in list(bpy.data.objects):
    if any(k in o.name for k in ('bikini','thong','strap','body-hide','underband')):
        bpy.data.objects.remove(o,do_unlink=True)

mw=body.matrix_world
verts=[mw@v.co for v in body.data.vertices]
nm=mw.to_3x3().inverted().transposed()
norms=[]
for v in body.data.vertices:
    n=nm@v.normal; n.normalize(); norms.append(n)
deps=bpy.context.evaluated_depsgraph_get()
bvh=BVHTree.FromObject(body,deps)

def mat(name,rgb,rough=0.5):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*rgb,1); b.inputs['Roughness'].default_value=rough
    m.diffuse_color=(*rgb,1); return m
HIDE=mat('body-hide',(0.45,0.28,0.22))

def shell(name,face_filter,offset,material,coll):
    faces=[]; used={}
    for p in body.data.polygons:
        c=mw@p.center; n=nm@p.normal; n.normalize()
        if not face_filter(c,n): continue
        idx=[]
        for vi in p.vertices:
            if vi not in used: used[vi]=len(used)
            idx.append(used[vi])
        faces.append(idx)
    if not faces: print('EMPTY',name); return None
    src=list(used.keys())
    coords=[verts[vi]+norms[vi]*offset for vi in src]
    from collections import Counter,defaultdict
    ec=Counter(); adj=defaultdict(set)
    for f in faces:
        for a,b in zip(f,f[1:]+f[:1]):
            ec[tuple(sorted((a,b)))]+=1; adj[a].add(b); adj[b].add(a)
    bnd={i for e,c in ec.items() if c==1 for i in e}
    for _ in range(6):
        new=list(coords)
        for i in bnd:
            nb=[j for j in adj[i] if j in bnd]
            if nb:
                avg=sum((coords[j] for j in nb),Vector())/len(nb)
                new[i]=coords[i]*0.45+avg*0.55
        coords=new
    for i in bnd:
        loc,n,idx,d=bvh.find_nearest(coords[i]); coords[i]=loc+n*offset
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(c) for c in coords],[],faces); me.update()
    ob=bpy.data.objects.new(name,me); coll.objects.link(ob)
    me.materials.append(material)
    for vg in body.vertex_groups: ob.vertex_groups.new(name=vg.name)
    for new_i,vi in enumerate(src):
        for g in body.data.vertices[vi].groups:
            ob.vertex_groups[g.group].add([new_i],g.weight,'REPLACE')
    if body.data.shape_keys:
        ob.shape_key_add(name='Basis')
        for kb in body.data.shape_keys.key_blocks[1:]:
            sk=ob.shape_key_add(name=kb.name); sk.value=kb.value; sk.mute=kb.mute
            for new_i,vi in enumerate(src):
                sk.data[new_i].co=(mw@kb.data[vi].co)+norms[vi]*offset
    arm=ob.modifiers.new('Armature','ARMATURE'); arm.object=rig; ob.parent=rig
    for p in me.polygons: p.use_smooth=True
    return ob

def strap(name,points,width,material,coll):
    pts=[]
    for p in points:
        loc,n,idx,d=bvh.find_nearest(Vector(p)); pts.append(loc+n*0.012)
    for _ in range(3):
        new=[pts[0]]
        for a,b in zip(pts,pts[1:]): new+=[(a*3+b)/4,(a+b)/2,(a+3*b)/4]
        new.append(pts[-1]); pts=new
        pts=[bvh.find_nearest(p)[0]+bvh.find_nearest(p)[1]*0.012 for p in pts]
    vs=[]; faces=[]
    for i,p in enumerate(pts):
        tan=((pts[1]-p) if i==0 else (p-pts[-2]) if i==len(pts)-1 else (pts[i+1]-pts[i-1])).normalized()
        loc,n,idx,d=bvh.find_nearest(p)
        side=tan.cross(n).normalized()*width/2
        vs+=[tuple(p-side),tuple(p+side)]
        if i: faces.append([2*i-2,2*i-1,2*i+1,2*i])
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],faces); me.update()
    ob=bpy.data.objects.new(name,me); coll.objects.link(ob); me.materials.append(material)
    so=ob.modifiers.new('cloth','SOLIDIFY'); so.thickness=0.006; so.offset=1.0
    bpy.context.view_layer.objects.active=ob; bpy.ops.object.modifier_apply(modifier=so.name)
    for vg in body.vertex_groups: ob.vertex_groups.new(name=vg.name)
    for i,v in enumerate(ob.data.vertices):
        loc,n,idx,d=bvh.find_nearest(v.co)
        poly=body.data.polygons[idx]
        vi=min(poly.vertices,key=lambda j:(verts[j]-v.co).length)
        for g in body.data.vertices[vi].groups:
            ob.vertex_groups[g.group].add([i],g.weight,'REPLACE')
    arm=ob.modifiers.new('Armature','ARMATURE'); arm.object=rig; ob.parent=rig
    for p in me.polygons: p.use_smooth=True
    return ob

# ---- cut definitions (region params on body surface; apex z2.90 x+-0.25,
#      pelvic floor z1.925, mons/hip landmarks from fitfix diagnosis) ----
def cup(side,rx,rz,taper,zc=2.90):
    def f(c,n):
        if side*c.x<0.015 or n.y>0.35 or c.y>-0.28: return False
        dx=(abs(c.x)-0.25)/rx; dz=(c.z-zc)/rz
        if dz>0: dx/=max(0.2,1-taper*dz)
        return dx*dx+dz*dz<1.0
    return f
def bandeau(c,n):
    return 2.80<c.z<3.04 and abs(c.x)<0.44 and c.y<0.16 and n.y<0.55
def panel(half0,half1,top0,toprise):
    def f(c,n):
        if n.y>0.20 or c.y>-0.08 or c.y<-0.42: return False
        if c.z<1.925 or c.z>2.52: return False
        t=(c.z-1.925)/0.5; half=half0+(half1-half0)*t
        return abs(c.x)<half and c.z<top0+toprise*abs(c.x)
    return f
def backstrip(half,z0,z1):
    return lambda c,n: abs(c.x)<half and z0<c.z<z1 and n.y>0.25 and c.y>0.05

SETS=[
 # name, color, top(kind,params), bottom(panel params, back params, strap style)
 ('1-micro-triangle-perfectV',(0.02,0.42,0.07),('cup',0.105,0.135,0.75),
  ((0.075,0.16,2.24,0.85),(0.045,2.02,2.42),'v')),
 ('2-teardrop-brazilian',(0.55,0.03,0.10),('cup',0.125,0.20,0.85),
  ((0.09,0.19,2.28,1.0),(0.085,2.05,2.44),'vhigh')),
 ('3-bandeau-tanga',(0.75,0.35,0.02),('bandeau',),
  ((0.10,0.20,2.30,0.45),(0.065,2.02,2.40),'side')),
 ('4-halter-deepV-gstring',(0.05,0.05,0.55),('cup',0.09,0.23,0.55),
  ((0.055,0.115,2.20,1.1),(0.02,2.02,2.42),'string')),
 ('5-scoop-tieside-cheeky',(0.65,0.10,0.45),('cup',0.15,0.11,0.25,2.86),
  ((0.105,0.21,2.32,0.35),(0.12,2.08,2.42),'tieside')),
 ('6-micro-string-microfront',(0.02,0.02,0.02),('cup',0.085,0.11,0.8),
  ((0.05,0.10,2.16,1.2),(0.018,2.02,2.42),'string')),
]

manifest=[]
for name,rgb,top,(pp,bp,style) in SETS:
    coll=bpy.data.collections.new(name); bpy.context.scene.collection.children.link(coll)
    M=mat('opt-'+name,rgb)
    if top[0]=='cup':
        zc=top[4] if len(top)>4 else 2.90
        for side,lab in ((-1,'L'),(1,'R')):
            shell(f'{name} cup {lab}',cup(side,top[1],top[2],top[3],zc),0.010,M,coll)
            shell(f'{name} hide cup {lab}',cup(side,top[1],top[2],top[3],zc),-0.004,HIDE,coll)
            # shoulder/halter strap from cup point over shoulder (halter: to neck)
            if name.startswith('4'):
                strap(f'{name} halter {lab}',[(side*0.25,-0.50,3.10),(side*0.18,-0.34,3.30),(side*0.08,-0.10,3.42),(0,0.10,3.40)],0.02,M,coll)
            else:
                strap(f'{name} shoulder {lab}',[(side*0.25,-0.52,3.04),(side*0.24,-0.36,3.22),(side*0.23,-0.12,3.34),(side*0.24,0.10,3.28),(side*0.24,0.18,2.80)],0.022,M,coll)
        # centre connector strap between cups, on surface
        strap(f'{name} centre strap',[( -0.16,-0.55,2.88),(0,-0.60,2.86),(0.16,-0.55,2.88)],0.02,M,coll)
        band=[(0.36*math.sin(a),-0.02-0.34*math.cos(a),2.70) for a in [i*math.pi/8 for i in range(17)]]
        strap(f'{name} underband',band,0.028,M,coll)
    else:
        shell(f'{name} bandeau',bandeau,0.010,M,coll)
        shell(f'{name} hide bandeau',bandeau,-0.004,HIDE,coll)
    shell(f'{name} front panel',panel(*pp),0.010,M,coll)
    shell(f'{name} hide panel',panel(*pp),-0.004,HIDE,coll)
    shell(f'{name} back strip',backstrip(*bp),0.010,M,coll)
    w={'v':0.028,'vhigh':0.026,'side':0.04,'string':0.012,'tieside':0.02}[style]
    hz={'v':2.44,'vhigh':2.50,'side':2.36,'string':2.46,'tieside':2.34}[style]
    for side,lab in ((-1,'L'),(1,'R')):
        strap(f'{name} hip strap {lab}',
          [(side*pp[1]*0.8,-0.30,2.30),(side*0.26,-0.24,hz-0.04),(side*0.38,-0.10,hz),
           (side*0.40,0.06,hz),(side*0.28,0.18,hz-0.02),(0,0.23,hz-0.02)],w,M,coll)
        if style=='tieside':  # bow tails at hip
            strap(f'{name} tie bow {lab}',[(side*0.40,-0.02,hz),(side*0.47,-0.06,hz-0.10),(side*0.45,-0.02,hz-0.22)],0.018,M,coll)
    strap(f'{name} under strip',[(0,-0.26,1.96),(0,-0.20,1.90),(0,-0.08,1.87),(0,0.04,1.88),(0,0.14,1.96),(0,0.20,2.08)],0.07 if style!='string' else 0.04,M,coll)
    # clearance stats
    stats={}
    for o in coll.objects:
        if o.type=='MESH' and 'hide' not in o.name:
            ds=sorted(bvh.find_nearest(o.matrix_world@v.co)[3] for v in o.data.vertices)
            stats[o.name]={'med_mm':round(ds[len(ds)//2]*394,1),'p90_mm':round(ds[int(len(ds)*.9)]*394,1),'verts':len(ds)}
    manifest.append({'set':name,'color':rgb,'top':str(top),'panel':pp,'back':bp,'strap':style,'clearance':stats})
    coll.hide_render=True; coll.hide_viewport=True
    print('SET',name,'objects',len(coll.objects))

json.dump(manifest,open(f'{OUTDIR}/work/options-manifest.json','w'),indent=1)
bpy.ops.wm.save_as_mainfile(filepath=f'{OUTDIR}/work/pond-bikini-options.blend')
print('SAVED options blend, sets',len(SETS))
