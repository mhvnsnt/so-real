"""Sparse bikini cut options on Pond, permanent shell-fit method.
Each cut = region definition on the model's own morphed surface; shell offset
along normals, exact weights + shape keys copied, body-hide underneath,
surface-following straps. Perfect fitfix bottom is set 1, unchanged params.
Variants are ADDITIONAL options, nothing replaced."""
import bpy, math, json, os
from mathutils import Vector
from mathutils.bvhtree import BVHTree

SRC='/home/hatch/workspace/3d-show-casting/pond-bikini-fitfix/work/pond-bikini-fitfix.blend'
OUTDIR='/home/hatch/workspace/3d-show-casting/pond-bikini-library'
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

# cut defs (same landmarks as options round)
def cup(side,rx,rz,taper,zc=2.90):
    def f(c,n):
        if side*c.x<0.015 or n.y>0.35 or c.y>-0.28: return False
        dx=(abs(c.x)-0.25)/rx; dz=(c.z-zc)/rz
        if dz>0: dx/=max(0.2,1-taper*dz)
        return dx*dx+dz*dz<1.0
    return f
def bandeau(z0=2.82,z1=3.02):
    return lambda c,n: z0<c.z<z1 and abs(c.x)<0.44 and c.y<0.16 and n.y<0.55
def panel(half0,half1,top0,toprise):
    def f(c,n):
        if n.y>0.20 or c.y>-0.08 or c.y<-0.42: return False
        if c.z<1.925 or c.z>2.52: return False
        t=(c.z-1.925)/0.5; half=half0+(half1-half0)*t
        return abs(c.x)<half and c.z<top0+toprise*abs(c.x)
    return f
def backstrip(half,z0,z1):
    return lambda c,n: abs(c.x)<half and z0<c.z<z1 and n.y>0.25 and c.y>0.05

def pmat(name,kind,c1,c2,metal=0.0,rough=0.45,sheen=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=rough
    b.inputs['Metallic'].default_value=metal
    if 'Sheen Weight' in b.inputs: b.inputs['Sheen Weight'].default_value=sheen
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value=(6,6,6)
    nt.links.new(tc.outputs['Object'],mp.inputs['Vector'])
    mix=nt.nodes.new('ShaderNodeMixRGB'); mix.inputs[1].default_value=(*c1,1); mix.inputs[2].default_value=(*c2,1)
    fac=None
    if kind=='stripes':
        n=nt.nodes.new('ShaderNodeTexWave'); n.inputs['Scale'].default_value=4; nt.links.new(mp.outputs[0],n.inputs[0]); fac=n.outputs['Color']
    elif kind=='dots':
        n=nt.nodes.new('ShaderNodeTexVoronoi'); n.feature='DISTANCE_TO_EDGE'; n.inputs['Scale'].default_value=7
        nt.links.new(mp.outputs[0],n.inputs[0])
        r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=0.12; r.color_ramp.elements[1].position=0.2
        nt.links.new(n.outputs['Distance'],r.inputs[0]); fac=r.outputs[0]
    elif kind=='checker':
        n=nt.nodes.new('ShaderNodeTexChecker'); n.inputs['Scale'].default_value=8; nt.links.new(mp.outputs[0],n.inputs[0]); fac=n.outputs['Color']
    elif kind=='leopard':
        n=nt.nodes.new('ShaderNodeTexVoronoi'); n.inputs['Scale'].default_value=5; nt.links.new(mp.outputs[0],n.inputs[0]); fac=n.outputs['Color']
    elif kind=='camo':
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3.5; n.inputs['Detail'].default_value=4
        nt.links.new(mp.outputs[0],n.inputs[0])
        r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=0.42; r.color_ramp.elements[1].position=0.55
        nt.links.new(n.outputs['Fac'],r.inputs[0]); fac=r.outputs[0]
    elif kind=='twotone':
        sep=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sep.inputs[0])
        r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=0.48; r.color_ramp.elements[1].position=0.52
        mathn=nt.nodes.new('ShaderNodeMath'); mathn.operation='ADD'; mathn.inputs[1].default_value=0.5
        nt.links.new(sep.outputs['X'],mathn.inputs[0]); nt.links.new(mathn.outputs[0],r.inputs[0]); fac=r.outputs[0]
    elif kind=='iridescent':
        lw=nt.nodes.new('ShaderNodeLayerWeight'); fac=lw.outputs['Fresnel']
    elif kind=='meshnet':
        n=nt.nodes.new('ShaderNodeTexChecker'); n.inputs['Scale'].default_value=26; nt.links.new(mp.outputs[0],n.inputs[0]); fac=n.outputs['Color']
    if fac is not None:
        nt.links.new(fac,mix.inputs[0]); nt.links.new(mix.outputs[0],b.inputs['Base Color'])
    else:
        b.inputs['Base Color'].default_value=(*c1,1)
    m.diffuse_color=(*c1,1); return m

# name, pattern, c1, c2, metal, rough, top, panel, back, hipstyle, extra-strap-system
SETS=[
 ('07-crisscross-wrap','twotone',(0.6,0.02,0.25),(0.02,0.02,0.05),0,0.4,('cup',0.095,0.14,0.8),(0.06,0.13,2.20,1.0),(0.03,2.02,2.42),'string','crisscross'),
 ('08-caged-multistrap','stripes',(0.75,0.75,0.78),(0.03,0.03,0.08),0.6,0.3,('cup',0.09,0.12,0.85),(0.055,0.115,2.18,1.1),(0.025,2.02,2.42),'string','cage'),
 ('09-slingshot-monokini','iridescent',(0.05,0.35,0.6),(0.6,0.1,0.7),0.2,0.25,('cup',0.085,0.16,0.7),(0.05,0.11,2.18,1.15),(0.02,2.02,2.44),'string','slingshot'),
 ('10-harness','leopard',(0.55,0.35,0.12),(0.08,0.04,0.02),0,0.55,('cup',0.10,0.13,0.8),(0.065,0.14,2.22,0.95),(0.035,2.02,2.42),'v','harness'),
 ('11-laceup-front','dots',(0.85,0.8,0.75),(0.65,0.05,0.15),0,0.5,('cup',0.105,0.15,0.75),(0.07,0.15,2.24,0.9),(0.04,2.02,2.42),'v','laceup'),
 ('12-wrap-waist-ties','camo',(0.15,0.3,0.12),(0.45,0.4,0.2),0,0.6,('cup',0.11,0.14,0.7),(0.07,0.15,2.22,0.9),(0.04,2.02,2.42),'tieside','wrap'),
 ('13-keyhole-centre','checker',(0.8,0.08,0.08),(0.9,0.9,0.9),0,0.45,('cup',0.10,0.16,0.65),(0.065,0.14,2.22,0.95),(0.035,2.02,2.42),'v','keyhole'),
 ('14-asym-oneshoulder','twotone',(0.9,0.45,0.02),(0.35,0.05,0.55),0,0.4,('cup',0.10,0.14,0.75),(0.06,0.13,2.20,1.05),(0.03,2.02,2.42),'string','asym'),
 ('15-double-strap','stripes',(0.02,0.55,0.5),(0.9,0.85,0.1),0,0.4,('cup',0.09,0.12,0.85),(0.055,0.12,2.18,1.1),(0.025,2.02,2.42),'string','double'),
 ('16-cutout-bandeau','meshnet',(0.04,0.04,0.06),(0.5,0.05,0.3),0.1,0.5,('bandeau',2.84,3.00),(0.06,0.13,2.20,1.0),(0.03,2.02,2.42),'string','cutout'),
 ('17-metallic-micro','plain',(0.85,0.62,0.15),(0.85,0.62,0.15),1.0,0.22,('cup',0.08,0.105,0.85),(0.045,0.095,2.15,1.25),(0.018,2.02,2.42),'string','double'),
 ('18-velvet-sheen','plain',(0.25,0.02,0.35),(0.25,0.02,0.35),0,0.65,('cup',0.10,0.15,0.7),(0.065,0.14,2.22,0.95),(0.035,2.02,2.42),'v','crisscross'),
]
PALETTE={'green':(0.02,0.42,0.07),'red':(0.6,0.03,0.08),'hotpink':(0.85,0.08,0.4),'purple':(0.35,0.05,0.55),'royal':(0.05,0.1,0.65),'teal':(0.02,0.5,0.5),'orange':(0.85,0.4,0.02),'yellow':(0.9,0.75,0.05),'white':(0.92,0.92,0.92),'black':(0.02,0.02,0.02),'gold':(0.85,0.62,0.15),'silver':(0.75,0.76,0.8),'nude':(0.76,0.55,0.42),'sky':(0.35,0.65,0.9),'mint':(0.45,0.9,0.7),'coral':(0.95,0.4,0.3),'burgundy':(0.35,0.03,0.1),'navy':(0.03,0.06,0.25),'olive':(0.3,0.38,0.12),'lilac':(0.7,0.55,0.9)}

def band_pts(z,rx=0.37,ry=0.35):
    return [(rx*math.sin(a),-0.02-ry*math.cos(a),z) for a in [i*math.pi/8 for i in range(17)]]

manifest=[]
for name,pat,c1,c2,metal,rough,top,pp,bp,style,extra in SETS:
    num=name[:2]
    tcoll=bpy.data.collections.new('TOP'+num+'-'+name[3:]); bpy.context.scene.collection.children.link(tcoll)
    bcoll=bpy.data.collections.new('BOT'+num+'-'+name[3:]); bpy.context.scene.collection.children.link(bcoll)
    M=pmat('lib-'+name,pat,c1,c2,metal,rough,sheen=0.6 if name.startswith('18') else 0.0)
    if top[0]=='cup':
        for side,lab in ((-1,'L'),(1,'R')):
            shell(f'TOP{num} cup {lab}',cup(side,top[1],top[2],top[3]),0.010,M,tcoll)
            shell(f'TOP{num} hide cup {lab}',cup(side,top[1],top[2],top[3]),-0.004,HIDE,tcoll)
            if extra=='asym' and side<0: pass
            elif extra=='slingshot':
                strap(f'TOP{num} sling {lab}',[(side*0.25,-0.52,3.06),(side*0.20,-0.40,2.70),(side*0.16,-0.36,2.38),(side*0.10,-0.30,2.24)],0.018,M,bcoll)
                strap(f'TOP{num} shoulder {lab}',[(side*0.25,-0.52,3.04),(side*0.24,-0.30,3.28),(side*0.24,0.08,3.30),(side*0.24,0.18,2.85)],0.018,M,tcoll)
            else:
                strap(f'TOP{num} shoulder {lab}',[(side*0.25,-0.52,3.04),(side*0.24,-0.36,3.22),(side*0.23,-0.12,3.34),(side*0.24,0.10,3.28),(side*0.24,0.18,2.80)],0.018,M,tcoll)
            if extra=='double':
                strap(f'TOP{num} shoulder2 {lab}',[(side*0.18,-0.54,3.02),(side*0.17,-0.38,3.20),(side*0.16,-0.12,3.32),(side*0.17,0.10,3.26),(side*0.17,0.18,2.80)],0.012,M,tcoll)
        strap(f'TOP{num} centre strap',[(-0.16,-0.55,2.88),(0,-0.60,2.86),(0.16,-0.55,2.88)],0.018,M,tcoll)
        strap(f'TOP{num} underband',band_pts(2.70),0.026,M,tcoll)
    else:
        shell(f'TOP{num} bandeau',bandeau(top[1],top[2]),0.010,M,tcoll)
        shell(f'TOP{num} hide bandeau',bandeau(top[1],top[2]),-0.004,HIDE,tcoll)
        strap(f'TOP{num} underband',band_pts(2.72),0.022,M,tcoll)
    # extra strap systems (surface-following)
    if extra=='crisscross':
        for s in (-1,1):
            strap(f'{name} xstrap {s}',[(s*0.25,-0.52,3.00),(s*0.10,-0.44,2.78),(-s*0.12,-0.40,2.56),(-s*0.30,-0.28,2.40),(-s*0.38,-0.08,2.44)],0.016,M,tcoll)
    elif extra=='cage':
        for i,z in enumerate((2.62,2.52,2.42)):
            strap(f'{name} cage band {i}',band_pts(z,0.36,0.33),0.014,M,tcoll)
    elif extra=='harness':
        strap(f'{name} waist band',band_pts(2.48,0.35,0.31),0.02,M,tcoll)
        for s in (-1,1):
            strap(f'{name} harness v {s}',[(s*0.20,-0.50,2.84),(s*0.20,-0.44,2.66),(s*0.20,-0.38,2.48)],0.016,M,tcoll)
    elif extra=='laceup':
        pts=[]
        for i in range(7):
            pts.append(((-0.09 if i%2==0 else 0.09),-0.46,2.86-i*0.055))
        strap(f'{name} laceup',pts,0.012,M,tcoll)
    elif extra=='wrap':
        strap(f'{name} wrap band',band_pts(2.46,0.35,0.31),0.03,M,bcoll)
        strap(f'{name} wrap band2',band_pts(2.38,0.36,0.32),0.03,M,bcoll)
    elif extra=='keyhole':
        strap(f'{name} keyhole ring',[(-0.10,-0.56,2.92),(0,-0.60,2.98),(0.10,-0.56,2.92),(0.08,-0.58,2.80),(0,-0.60,2.76),(-0.08,-0.58,2.80),(-0.10,-0.56,2.92)],0.014,M,tcoll)
    elif extra=='asym':
        strap(f'{name} asym strap',[(0.25,-0.52,3.04),(0.10,-0.42,3.24),(-0.08,-0.28,3.36),(-0.22,-0.05,3.34),(-0.24,0.14,3.05)],0.022,M,tcoll)
    elif extra=='cutout':
        for s in (-1,1):
            strap(f'{name} cutout strap {s}',[(s*0.30,-0.42,2.96),(s*0.22,-0.36,3.18),(s*0.20,-0.10,3.32),(s*0.22,0.12,3.24)],0.014,M,tcoll)
    # bottom (interchangeable collection)
    shell(f'BOT{num} front panel',panel(*pp),0.010,M,bcoll)
    shell(f'BOT{num} hide panel',panel(*pp),-0.004,HIDE,bcoll)
    shell(f'BOT{num} back strip',backstrip(*bp),0.010,M,bcoll)
    w={'v':0.026,'string':0.011,'tieside':0.018}[style]; hz={'v':2.44,'string':2.47,'tieside':2.34}[style]
    for side,lab in ((-1,'L'),(1,'R')):
        strap(f'BOT{num} hip strap {lab}',[(side*pp[1]*0.8,-0.30,2.30),(side*0.26,-0.24,hz-0.04),(side*0.38,-0.10,hz),(side*0.40,0.06,hz),(side*0.28,0.18,hz-0.02),(0,0.23,hz-0.02)],w,M,bcoll)
        if extra=='double':
            strap(f'BOT{num} hip strap2 {lab}',[(side*pp[1]*0.7,-0.31,2.24),(side*0.25,-0.26,hz-0.10),(side*0.37,-0.12,hz-0.07),(side*0.39,0.05,hz-0.07),(side*0.27,0.17,hz-0.09),(0,0.22,hz-0.09)],0.010,M,bcoll)
        if style=='tieside':
            strap(f'BOT{num} tie bow {lab}',[(side*0.40,-0.02,hz),(side*0.47,-0.06,hz-0.10),(side*0.45,-0.02,hz-0.22)],0.016,M,bcoll)
    strap(f'BOT{num} under strip',[(0,-0.26,1.96),(0,-0.20,1.90),(0,-0.08,1.87),(0,0.04,1.88),(0,0.14,1.96),(0,0.20,2.08)],0.065 if style!='string' else 0.038,M,bcoll)
    stats={}
    for coll in (tcoll,bcoll):
        for o in coll.objects:
            if o.type=='MESH' and 'hide' not in o.name:
                ds=sorted(bvh.find_nearest(o.matrix_world@v.co)[3] for v in o.data.vertices)
                stats[o.name]={'med_mm':round(ds[len(ds)//2]*394,1),'p90_mm':round(ds[int(len(ds)*.9)]*394,1),'verts':len(ds),
                               'shape_keys':len(o.data.shape_keys.key_blocks) if o.data.shape_keys else 0}
    manifest.append({'set':name,'top_collection':tcoll.name,'bottom_collection':bcoll.name,'pattern':pat,
                     'color1':c1,'color2':c2,'metallic':metal,'roughness':rough,'extra_straps':extra,
                     'panel':pp,'back':bp,'hip_style':style,'clearance':stats})
    tcoll.hide_render=True; tcoll.hide_viewport=True; bcoll.hide_render=True; bcoll.hide_viewport=True
    print('SET',name,'top objs',len(tcoll.objects),'bot objs',len(bcoll.objects))

json.dump({'sets':manifest,'palette_any_color':PALETTE,
           'interchange':'TOPnn and BOTnn collections toggle independently; any top with any bottom',
           'recolor':'recolor.py SET COLOR1 [COLOR2] or edit lib-<set> material MixRGB inputs; palette names or r,g,b',
           'morph_fit':'shells carry exact body weights + all shape keys copied per-vertex; morphing body morphs garment identically'},
          open(f'{OUTDIR}/work/library-manifest.json','w'),indent=1)
bpy.ops.wm.save_as_mainfile(filepath=f'{OUTDIR}/work/pond-bikini-library.blend')
print('SAVED library blend sets',len(SETS),'body shape keys',len(body.data.shape_keys.key_blocks) if body.data.shape_keys else 0)
print('SHAPEKEYS',[kb.name for kb in body.data.shape_keys.key_blocks])
