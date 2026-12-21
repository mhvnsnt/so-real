#!/usr/bin/env python3
"""Kiriko + Adri alive together in Leonida street. So Real show proof.
Kiriko: DEFAULT textured source outfit (red fox-ear visor mask/horn hat +
bow + red bikini bottoms, Kiriko-textured.glb sha256 61350ac1...ffd48,
wardrobe cc55775), tattoos on skin, teal hair. Adri: approved colorful
rainbow top+pants, Hair1 brown wavy source-exact hierarchy untouched.
World: Leonida v4 real layout data (terrain/buildings/roads/ground grid);
cars/buildings authored stand-ins, no GTA VI meshes held. Blender 4.0.2
Workbench texture, native 12fps. Usage: blender -b --python scene.py -- still|anim
"""
import bpy, json, math, os, random, sys, time
import numpy as np
from mathutils import Vector, Matrix, Quaternion
MODE = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else 'still'
W = os.path.expanduser('~/workspace/universal-walk-leonida-v12/work')
ASSETS=W+'/assets'
FPS, DUR = int(os.environ.get('FPS','12')), float(os.environ.get('DUR','5.0'))
NFRAMES = int(FPS * DUR)
WALK_ENV, WALK_PHASE = 0.0, 0.0
PHASE = {'kiriko': 0.0, 'adri': 0.0}
CYCLE_LEN = {'kiriko': 1.35, 'adri': 1.45}  # m per full cycle, measured foot swing
GAIT_REC = {'kiriko': [], 'adri': []}
COLL_REC = []
BLEND_PREV = {}
BLEND_MAX = {'kiriko': 0.0, 'adri': 0.0}
def log(*a): pass
OLD = "/home/hatch/workspace/so-real-leonida/work/"
d = np.load(OLD + "leonida.npz"); lines = json.load(open(OLD + "lines.json"))
CX, CY = -1042.0, -890.0
random.seed(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; scene = sc
sc.unit_settings.system = 'METRIC'; sc.unit_settings.scale_length = 1.0
world = bpy.data.worlds.new("W"); sc.world = world; world.use_nodes = True
_bg=world.node_tree.nodes["Background"]
_sky=world.node_tree.nodes.new("ShaderNodeTexSky"); _sky.sky_type='MULTIPLE_SCATTERING' if 'MULTIPLE_SCATTERING' in [e.identifier for e in _sky.bl_rna.properties['sky_type'].enum_items] else 'NISHITA'
_sky.sun_elevation=math.radians(52); _sky.sun_rotation=math.radians(35); _sky.altitude=60
world.node_tree.links.new(_sky.outputs["Color"],_bg.inputs[0]); _bg.inputs[1].default_value=0.50
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", 'SUN')); sc.collection.objects.link(sun)
sun.rotation_euler = (math.radians(42), 0, math.radians(35)); sun.data.energy = 3.6; sun.data.angle=math.radians(2.5)
def tex_mat(name,path,rough=0.85,vertex_tint=False,tint=1.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    bsdf=nt.nodes["Principled BSDF"]; bsdf.inputs["Roughness"].default_value=rough
    t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(path); t.extension='REPEAT'
    if vertex_tint:
        vc=nt.nodes.new("ShaderNodeVertexColor"); mix=nt.nodes.new("ShaderNodeMixRGB")
        mix.blend_type='MULTIPLY'; mix.inputs[0].default_value=1.0
        nt.links.new(t.outputs["Color"],mix.inputs[1]); nt.links.new(vc.outputs["Color"],mix.inputs[2])
        nt.links.new(mix.outputs["Color"],bsdf.inputs["Base Color"])
    else:
        nt.links.new(t.outputs["Color"],bsdf.inputs["Base Color"])
    if tint!=1.0:
        _mul=nt.nodes.new("ShaderNodeMixRGB"); _mul.blend_type='MULTIPLY'; _mul.inputs[0].default_value=1.0
        _mul.inputs[2].default_value=(tint,tint,tint,1)
        for _l in list(nt.links):
            if _l.to_node==bsdf and _l.to_socket.name=="Base Color":
                nt.links.new(_l.from_socket,_mul.inputs[1]); nt.links.remove(_l)
        nt.links.new(_mul.outputs["Color"],bsdf.inputs["Base Color"])
    # full PBR: sibling normal (_nor_gl) + roughness (_Rough) maps when held
    import os as _o
    _base=path
    for _suf in ("_Diffuse.jpg","_Diffuse_1k.jpg","_diff_1k.jpg"):
        if _base.endswith(_suf): _base=_base[:-len(_suf)]; break
    _nor=_base+"_nor_gl.jpg"; _rgh=_base+"_Rough.jpg"
    if not _o.path.exists(_nor) and _o.path.exists(_base+"_nor_gl_1k.jpg"): _nor=_base+"_nor_gl_1k.jpg"
    if not _o.path.exists(_rgh) and _o.path.exists(_base+"_Rough_1k.jpg"): _rgh=_base+"_Rough_1k.jpg"
    if _o.path.exists(_nor):
        _nt2=nt.nodes.new("ShaderNodeTexImage"); _nt2.image=bpy.data.images.load(_nor)
        _nt2.image.colorspace_settings.name='Non-Color'; _nt2.extension='REPEAT'
        _nm=nt.nodes.new("ShaderNodeNormalMap"); _nm.inputs["Strength"].default_value=0.85
        nt.links.new(_nt2.outputs["Color"],_nm.inputs["Color"]); nt.links.new(_nm.outputs["Normal"],bsdf.inputs["Normal"])
    else:
        _bump=nt.nodes.new("ShaderNodeBump"); _bump.inputs["Strength"].default_value=0.35; _bump.inputs["Distance"].default_value=0.04
        nt.links.new(t.outputs["Color"],_bump.inputs["Height"]); nt.links.new(_bump.outputs["Normal"],bsdf.inputs["Normal"])
    _ao=_base+"_AO.jpg"
    if _o.path.exists(_ao):
        _at=nt.nodes.new("ShaderNodeTexImage"); _at.image=bpy.data.images.load(_ao)
        _at.image.colorspace_settings.name='Non-Color'; _at.extension='REPEAT'
        _am=nt.nodes.new("ShaderNodeMixRGB"); _am.blend_type='MULTIPLY'; _am.inputs[0].default_value=0.85
        for _l in list(nt.links):
            if _l.to_node==bsdf and _l.to_socket.name=="Base Color":
                nt.links.new(_l.from_socket,_am.inputs[1]); nt.links.remove(_l)
        nt.links.new(_at.outputs["Color"],_am.inputs[2])
        nt.links.new(_am.outputs["Color"],bsdf.inputs["Base Color"])
    if _o.path.exists(_rgh):
        _rt=nt.nodes.new("ShaderNodeTexImage"); _rt.image=bpy.data.images.load(_rgh)
        _rt.image.colorspace_settings.name='Non-Color'; _rt.extension='REPEAT'
        nt.links.new(_rt.outputs["Color"],bsdf.inputs["Roughness"])
    return m
def col_mat(name,col,rough=0.8,metal=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*col,1)
    b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    return m
FACADE=tex_mat("facade concrete_tile_facade PolyHaven CC0 2.1m tile",ASSETS+"/facade_Diffuse.jpg",0.85,True,tint=0.95)
STORE=tex_mat("storefront brick_pavement_02 PolyHaven CC0",ASSETS+"/paving_Diffuse.jpg",0.8,True)
ROOF=tex_mat("roof gravel PolyHaven CC0",ASSETS+"/gravel_Diffuse.jpg",0.95,True)
ASPH=tex_mat("asphalt_02 PolyHaven CC0",ASSETS+"/asphalt_Diffuse.jpg",0.95,tint=0.8)
CONC=tex_mat("brushed_concrete PolyHaven CC0",ASSETS+"/concrete_Diffuse.jpg",0.95,tint=0.85)

def mesh_obj(name,verts,faces,mats,uvs=None,colors=None,mat_idx=None):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o)
    for m in mats: me.materials.append(m)
    if mat_idx:
        for p,i in zip(me.polygons,mat_idx): p.material_index=i
    if uvs:
        uv=me.uv_layers.new(name="UVMap")
        for loop in me.loops: uv.data[loop.index].uv=uvs[loop.vertex_index]
    if colors:
        ca=me.color_attributes.new(name="Col",type='FLOAT_COLOR',domain='POINT')
        for i,c in enumerate(colors): ca.data[i].color=(*c,1)
    return o

# ---- ground: real land.webp, exact 8 m/px bounds x[-11344,4072] y[-9680,11216]
LAND=tex_mat("ground grass PolyHaven CC0 (land.webp swept, in repo)",
  "/home/hatch/workspace/xxxsl-game/siren_league_game/assets/env_pbr/grass_Diffuse.jpg",1.0)
# clamp texture repeat off via material node
for n in LAND.node_tree.nodes:
    if n.type=='TEX_IMAGE': n.extension='EXTEND'
R=420
verts=[(-R,-R,0.0),(R,-R,0.0),(R,R,0.0),(-R,R,0.0)]
def land_uv(x,y): return ((CX+x+11344)/15416.0,(CY+y+9680)/20896.0)
mesh_obj("ground land.webp true scale",verts,[(0,1,2,3)],[LAND],
         uvs=[land_uv(x,y) for x,y,z in verts])

# ---- buildings: real footprints/heights, facade UV in metres
PALETTE=[(1.0,0.85,0.70),(1.0,0.65,0.62),(0.55,0.85,0.92),(0.98,0.82,0.45),
         (0.65,0.92,0.70),(0.92,0.70,0.92),(0.95,0.93,0.88),(0.62,0.72,0.95),
         (1.0,0.60,0.45),(0.45,0.88,0.78)]
mask=(np.abs(d["bx"]-CX)<85)&(np.abs(d["by"]-CY)<85)
bx,by,bw,bd,bh,bgz=[d[k][mask] for k in ("bx","by","bw","bd","bh","bgz")]
print("buildings in 1040m crop",len(bx))
verts=[];faces=[];uvs=[];cols=[];midx=[]
def quad(p1,p2,p3,p4,uv1,uv2,uv3,uv4,col,mi):
    i=len(verts); verts.extend([p1,p2,p3,p4]); faces.append((i,i+1,i+2,i+3))
    uvs.extend([uv1,uv2,uv3,uv4]); cols.extend([col]*4); midx.append(mi)
for x,y,w,dep,h,g in zip(bx,by,bw,bd,bh,bgz):
    x0,x1=x-CX,x+w-CX; y1,y0=y-CY,y-dep-CY
    roof=g+h; base=min(g,1.0)
    if roof<3: continue
    col=PALETTE[hash((int(x),int(y)))%len(PALETTE)]
    store_h=4.0 if (roof-base>9 and abs(x-CX)<260 and abs(y-CY)<260) else 0.0
    # sides: (corner A, corner B, width)
    sides=[((x0,y0),(x1,y0),w),((x1,y0),(x1,y1),dep),((x1,y1),(x0,y1),w),((x0,y1),(x0,y0),dep)]
    for (ax,ay),(bbx,bby),wid in sides:
        z=base
        if store_h:
            quad((ax,ay,z),(bbx,bby,z),(bbx,bby,z+store_h),(ax,ay,z+store_h),
                 (0,0),(wid/6,0),(wid/6,0.67),(0,0.67),col,1); z+=store_h
        quad((ax,ay,z),(bbx,bby,z),(bbx,bby,roof),(ax,ay,roof),
             (0,0),(wid/3.5,0),(wid/3.5,(roof-z)/3.5),(0,(roof-z)/3.5),col,0)
    quad((x0,y0,roof),(x1,y0,roof),(x1,y1,roof),(x0,y1,roof),
         (0,0),(w/12,0),(w/12,dep/12),(0,dep/12),(0.9,0.88,0.85),2)
mesh_obj("Vice City buildings real footprint+roof height m",verts,faces,
         [FACADE,STORE,ROOF],uvs=uvs,colors=cols,mat_idx=midx)
print("building quads",len(faces))

GROUND_OBJS=[]
# ---- roads + sidewalks: real graph, real widths m
WIDTHS={0:22,1:14,2:10,3:6}  # expressway/A/B-C/service
for extra,mat,zoff,nm in [(7,CONC,0.01,"sidewalks"),(0,ASPH,0.02,"roads asphalt")]:
    verts=[];faces=[];uvs=[]
    for kind,ls in lines["roads"]:
        if kind>2: continue  # no floating expressway ribbons in frame
        wid=(WIDTHS[kind]+extra)/2
        for pts in ls:
            dist=0.0
            for (x1,y1,z1),(x2,y2,z2) in zip(pts,pts[1:]):
                if abs(x1-CX)>110 or abs(y1-CY)>110: continue
                dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy)
                if L<0.5: continue
                px,py=-dy/L*wid,dx/L*wid; i=len(verts)
                zz=max(z1,0.2)+zoff; zz2=max(z2,0.2)+zoff
                verts+=[(x1-CX+px,y1-CY+py,zz),(x1-CX-px,y1-CY-py,zz),
                        (x2-CX-px,y2-CY-py,zz2),(x2-CX+px,y2-CY+py,zz2)]
                faces.append((i,i+1,i+2,i+3))
                uvs+=[(0,dist/4),(wid*2/4,dist/4),(wid*2/4,(dist+L)/4),(0,(dist+L)/4)]
                dist+=L
    GROUND_OBJS.append(mesh_obj(nm,verts,faces,[mat],uvs=uvs))
    print(nm,len(faces))

# ---- props at real size: cars 4.8x1.9x1.45, palms 7m, lamps 6m
def box(name,loc,dim,mat,rz=0):
    bpy.ops.mesh.primitive_cube_add(location=loc); o=bpy.context.object; o.name=name
    o.dimensions=dim; o.rotation_euler=(0,0,rz); o.data.materials.append(mat)
    if 'car' in name or 'traffic' in name:  # rounded car body, not raw box
        bpy.context.view_layer.objects.active=o
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        bv=o.modifiers.new('bev','BEVEL'); bv.width=0.09; bv.segments=3
        bpy.ops.object.shade_smooth()
    return o
CARCOLS=[(0.8,0.1,0.1),(0.1,0.3,0.8),(0.95,0.95,0.95),(0.05,0.05,0.05),(0.95,0.7,0.1),(0.1,0.7,0.6)]
glass=col_mat("car glass",(0.1,0.2,0.3),0.2,0.4); tyre=col_mat("tyre",(0.02,0.02,0.02),0.95)
roadpts=[]
# ---- GROUND CONTROLLER: real GTA ground grid + road graph heights.
# Root cause of v2 clipping: Pond was placed at guessed z=2.1 while the
# road graph height at her spot is 2.5 and drawn asphalt 2.59, so her
# boots sat ~0.49 m under the street. Now every character/prop height
# comes from data: 8 m walkable ground grid (ground.bin.gz, decoded the
# same way Save Garage engine/teleport.py decodes it) bilinear-sampled,
# maxed with the nearest road-segment surface (+0.02 asphalt skin).
import gzip, struct, array
import os as _os
_gpath="/home/hatch/workspace/chimera-save-garage/save-garage-src/ui/map/ground.bin.gz"
_raw=gzip.decompress(open(_gpath,"rb").read()) if _os.path.exists(_gpath) else None
_ver,_cell,_gw,_gh,_gxmin,_gymax=struct.unpack_from('<HHHHii',_raw,4) if _raw else (0,8,0,0,0,0); _gn=_gw*_gh
def _plane(at):
    lo,hi=_raw[at:at+_gn],_raw[at+_gn:at+2*_gn]; b=bytearray(2*_gn)
    b[0::2],b[1::2]=lo,hi; return array.array('H',bytes(b))
_street=_plane(20) if _raw else []
def _cellz(col,row):
    if not _raw or not (0<=col<_gw and 0<=row<_gh): return None
    v=_street[row*_gw+col]
    return None if v in (0,1) else (v-4000)/10.0
def ground_grid(x,y):  # world metres -> street-level walkable z, bilinear
    fx=(x-_gxmin)/_cell-0.5; fy=(_gymax-y)/_cell-0.5
    c0,r0=math.floor(fx),math.floor(fy); tx,ty=fx-c0,fy-r0
    vals=[(_cellz(c0+dc,r0+dr),(1-abs(tx-dc))*(1-abs(ty-dr)))
          for dc in (0,1) for dr in (0,1)]
    vals=[(z,w) for z,w in vals if z is not None]
    return sum(z*w for z,w in vals)/sum(w for z,w in vals) if vals else 0.0
ROADSEGS=[]
for kind,ls in lines["roads"]:
    if kind>3: continue
    for pts in ls:
        for a,b in zip(pts,pts[1:]):
            if abs(a[0]-CX)<300 and abs(a[1]-CY)<300:
                ROADSEGS.append((a,b,WIDTHS[kind]/2))
def road_surface(x,y):
    best=None
    for (x1,y1,z1),(x2,y2,z2),hw in ROADSEGS:
        dx,dy=x2-x1,y2-y1; L2=dx*dx+dy*dy
        if L2<0.01: continue
        t=max(0.0,min(1.0,((x-x1)*dx+(y-y1)*dy)/L2))
        px,py=x1+t*dx,y1+t*dy; dist=math.hypot(x-px,y-py)
        if dist<hw+3.5 and (best is None or dist<best[0]):
            # CONTACT = DRAWN mesh top: asphalt ribbon z+0.02 inside road,
            # concrete sidewalk ribbon z+0.01 in the 3.5m band outside it.
            # v3 gated feet to ground-grid 2.35 while drawn sidewalk was
            # 2.51 -> ankle-deep burial despite FLOORGATE passing.
            best=(dist,z1+t*(z2-z1)+(0.02 if dist<hw else 0.01))
    return best[1] if best else None
_SURFC={}
def surface_z(x,y):  # local scene coords -> contact surface height (cached 0.25 m)
    k=(round(x*4),round(y*4))
    if k in _SURFC: return _SURFC[k]
    wx,wy=CX+x,CY+y
    g=ground_grid(wx,wy); r=road_surface(wx,wy)
    v=max(g,r) if r is not None else g
    _SURFC[k]=v; return v
print("GROUND at Pond start: grid",round(ground_grid(CX,CY),3),
      "road",road_surface(CX,CY),"surface",round(surface_z(0,0),3))

# building footprints for capsule collision clearance
FOOT=[(float(x-CX),float(y-dep-CY),float(x+w-CX),float(y-CY))
      for x,y,w,dep in zip(bx,by,bw,bd)]
def building_clearance(x,y):
    m=1e9
    for x0,y0,x1,y1 in FOOT:
        dx=max(x0-x,0,x-x1); dy=max(y0-y,0,y-y1)
        m=min(m,math.hypot(dx,dy))
    return m
# ---------- pose helpers (armature-space world-axis rotations) ----------
def set_rot(arm, name, axis, angle):
    """Set pose bone rotation = rotation about armature-space axis (absolute, not compounding)."""
    pb = arm.pose.bones.get(name)
    if pb is None:
        return
    pb.rotation_mode = 'QUATERNION'
    rest = pb.bone.matrix_local.to_3x3()
    R = Matrix.Rotation(angle, 3, axis)
    pb.rotation_quaternion = (rest.inverted() @ R @ rest).to_quaternion()

def set_rot_euler(arm, name, rx, ry, rz):
    pb = arm.pose.bones.get(name)
    if pb is None:
        return
    pb.rotation_mode = 'QUATERNION'
    rest = pb.bone.matrix_local.to_3x3()
    R = (Matrix.Rotation(rz, 3, 'Z') @ Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rx, 3, 'X'))
    pb.rotation_quaternion = (rest.inverted() @ R @ rest).to_quaternion()

def set_loc(arm, name, offset):
    """Pose-bone location so bone head moves by armature-space offset."""
    pb = arm.pose.bones.get(name)
    if pb is None:
        return
    rest = pb.bone.matrix_local.to_3x3()
    pb.location = rest.inverted() @ Vector(offset)

def bone_head(arm, name):
    bpy.context.view_layer.update()
    return arm.pose.bones[name].matrix.translation.copy()

def rotate_bone_arm(arm, name, axis, angle):
    """Rotate pose bone about its head, axis in armature space, via pb.matrix."""
    bpy.context.view_layer.update()
    pb = arm.pose.bones[name]
    head = pb.matrix.translation.copy()
    M = (Matrix.Translation(head) @ Matrix.Rotation(angle, 4, axis)
         @ Matrix.Translation(-head) @ pb.matrix)
    pb.matrix = M
    bpy.context.view_layer.update()

def ccd_arm(arm, chain, hand_name, target, iters=8, pole=None):
    """Analytic two-bone IK: shoulder aims at pole-plane elbow, forearm aims at target."""
    log('ccd', arm.name, hand_name)
    target = Vector(target)
    bpy.context.view_layer.update()
    S = arm.pose.bones[chain[0]].matrix.translation.copy()
    E = arm.pose.bones[chain[1]].matrix.translation.copy()
    H = arm.pose.bones[hand_name].matrix.translation.copy()
    L1, L2 = (E - S).length, (H - E).length
    to_t = target - S
    d = max(0.05, min(to_t.length, L1 + L2 - 0.002))
    u = to_t.normalized()
    T = S + u * d
    a = (L1 * L1 - L2 * L2 + d * d) / (2 * d)
    h = math.sqrt(max(L1 * L1 - a * a, 0.0))
    P = Vector(pole) if pole is not None else E + Vector((0, 0.3, 0))
    w = P - S
    wperp = w - u * w.dot(u)
    if wperp.length < 1e-5:
        w = E - S
        wperp = w - u * w.dot(u)
    wperp.normalize()
    E_des = S + u * a + wperp * h
    v1, v2 = E - S, E_des - S
    axis = v1.cross(v2)
    if axis.length > 1e-6:
        rotate_bone_arm(arm, chain[0], axis.normalized(), v1.angle(v2))
    bpy.context.view_layer.update()
    E = arm.pose.bones[chain[1]].matrix.translation.copy()
    H = arm.pose.bones[hand_name].matrix.translation.copy()
    v1, v2 = H - E, T - E
    axis = v1.cross(v2)
    if axis.length > 1e-6 and v1.length > 1e-5 and v2.length > 1e-5:
        rotate_bone_arm(arm, chain[1], axis.normalized(), v1.angle(v2))

# ---------- per-girl bone maps ----------
KIR = dict(
    hip='hip', pelvis='pelvis', spine1='abdomenLower', spine2='abdomenUpper',
    chest='chestUpper', chest_lo='chestLower', neck='neckUpper', neck_lo='neckLower', head='head',
    shL='lShldrBend', foL='lForearmBend', handL='lHand',
    shR='rShldrBend', foR='rForearmBend', handR='rHand',
    colL='lCollar', colR='rCollar',
    thighL='lThighBend', shinL='lShin', thighR='rThighBend', shinR='rShin', footL='lFoot', footR='rFoot',
    jaw='lowerJaw', lipL='lLipCorner', lipR='rLipCorner',
    browL=['lBrowInner', 'lBrowMid', 'lBrowOuter'], browR=['rBrowInner', 'rBrowMid', 'rBrowOuter'],
    lidL='lEyelidUpper', lidR='rEyelidUpper', eyeL='lEye', eyeR='rEye',
    breastL='lBreast', breastR='rBreast', lip_lo='LipLowerMiddle',
)
ADRI = dict(
    hip='DEF-spine', pelvis='DEF-spine.001', spine1='DEF-spine.002', spine2='DEF-spine.003',
    chest='DEF-spine.004', chest_lo='DEF-spine.003', neck='DEF-spine.006', neck_lo='DEF-spine.005', head='DEF-spine.007',
    shL='DEF-upper_arm.L', foL='DEF-forearm.L', handL='DEF-hand.L',
    shR='DEF-upper_arm.R', foR='DEF-forearm.R', handR='DEF-hand.R',
    colL='DEF-shoulder.L', colR='DEF-shoulder.R',
    thighL='DEF-thigh.L', shinL='DEF-shin.L', thighR='DEF-thigh.R', shinR='DEF-shin.R', footL='DEF-foot.L', footR='DEF-foot.R',
    jaw='lowerJaw', lipL='lipCorner.L', lipR='lipCorner.R',
    browL=['browInner.L', 'browMid.L', 'browOuter.L'], browR=['browInner.R', 'browMid.R', 'browOuter.R'],
    lidL='eyelidUpper.L', lidR='eyelidUpper.R', eyeL='eye.L', eyeR='eye.R',
    breastL='lBreast', breastR='rBreast', lip_lo='lipLowerMiddle',
)
# Adri .001 segment bones share rotation to keep arm/leg chain smooth
ADRI_EXTRA = {'DEF-upper_arm.L': 'DEF-upper_arm.L.001', 'DEF-upper_arm.R': 'DEF-upper_arm.R.001',
              'DEF-forearm.L': 'DEF-forearm.L.001', 'DEF-forearm.R': 'DEF-forearm.R.001',
              'DEF-thigh.L': 'DEF-thigh.L.001', 'DEF-thigh.R': 'DEF-thigh.R.001',
              'DEF-shin.L': 'DEF-shin.L.001', 'DEF-shin.R': 'DEF-shin.R.001'}

def smoothstep(a, b, t):
    x = max(0.0, min(1.0, (t - a) / (b - a))) if b > a else (1.0 if t >= b else 0.0)
    return x * x * (3 - 2 * x)

def blink(t, period, offset, double_at=None):
    ph = (t + offset) % period
    v = 0.0
    if ph < 0.22:
        v = math.sin(ph / 0.22 * math.pi)
    if double_at is not None and abs(t - double_at) < 0.35:
        v = max(v, math.sin((t - double_at + 0.35) / 0.7 * math.pi * 2) ** 2)
    return max(0.0, min(1.0, v))

def talk_amp(t, spans):
    a = 0.0
    for (s, e) in spans:
        a = max(a, smoothstep(s, s + 0.25, t) * (1 - smoothstep(e - 0.25, e, t)))
    return a

# hand targets in armature space (rest A-pose: hand ~(+-0.52,-0.01,1.09), hip z~1.0)
HIPS_L = (0.215, -0.085, 1.055)
HIPS_R = (-0.215, -0.085, 1.055)

def pose_girl(arms, B, t, girl):
    """Pose all armature copies of one girl at time t. girl: 'kiriko'|'adri'"""
    if girl == 'kiriko':
        sway = math.sin(t * 0.9)          # slow sultry
        sway_amp, hip_shift, bounce = 0.045, 0.018, 0.004 * math.sin(t * 1.8)
        head_tilt = 0.10 + 0.05 * math.sin(t * 0.45)
        smile = 0.55 + 0.3 * smoothstep(8.5, 9.5, t)
        brow = 0.4 + 0.6 * talk_amp(t, [(6.0, 8.5)])
        talk = talk_amp(t, [(6.0, 8.5)])
        blink_v = blink(t, 3.4, 0.7)
        wink = smoothstep(10.8, 11.0, t) * (1 - smoothstep(11.4, 11.8, t))
        # gaze: look around, at Adri 7-10 (to her left = +X side? Adri is at +X, Kiriko faces -Y, Adri to her left), camera final
        gaze_yaw = 0.35 * math.sin(t * 0.55) + 0.55 * smoothstep(3.0, 3.6, t) * (1 - smoothstep(5.8, 6.4, t))
        gaze_yaw *= (1 - smoothstep(8.5, 9.2, t))
        gaze_pitch = 0.08 * math.sin(t * 0.8 + 1.0) - 0.12 * smoothstep(10.2, 10.6, t) * (1 - smoothstep(12.2, 12.6, t))
        # right hand: gesture while talking 4.6-6.4, wave 10.4-12.4
        gest = smoothstep(6.4, 6.8, t) * (1 - smoothstep(8.0, 8.5, t))
        wave = smoothstep(9.2, 9.6, t) * (1 - smoothstep(10.6, 11.0, t))
        _idle = 1.0 - WALK_ENV
        _hair_touch = smoothstep(0.15, 0.45, t) * (1 - smoothstep(0.65, 0.9, t)) + smoothstep(4.25, 4.55, t)
        handR_t = Vector(HIPS_R).lerp(Vector((-0.34, -0.30, 1.22)), gest)
        handR_t = handR_t.lerp(Vector((-0.30, -0.10, 1.50)), min(1.0,_hair_touch) * _idle)  # hair touch, sultry idle
        handR_t = handR_t.lerp(Vector((-0.42, -0.10, 1.72)), wave)
        handL_t = Vector(HIPS_L)
        wave_osc = wave * 0.10 * math.sin(t * 9.0)
    else:
        sway = math.sin(t * 1.7 + 0.8)    # bouncier, bigger
        sway_amp, hip_shift, bounce = 0.075, 0.028, 0.010 * abs(math.sin(t * 3.4))
        head_tilt = -0.07 + 0.07 * math.sin(t * 0.9 + 2.0)
        smile = 0.75 + 0.25 * smoothstep(8.5, 9.5, t)
        brow = 0.6 + 0.5 * talk_amp(t, [(3.0, 6.0)]) + 0.3*math.sin(t*2.3)
        talk = talk_amp(t, [(3.0, 6.0), (9.0, 11.6)])
        blink_v = blink(t, 2.7, 0.0, double_at=11.7)
        wink = 0.0
        gaze_yaw = 0.4 * math.sin(t * 0.7 + 1.5) - 0.55 * smoothstep(6.0, 6.6, t) * (1 - smoothstep(8.3, 8.9, t)) + 0.85*math.sin((t-8.5)*1.9)*smoothstep(8.5,9.2,t)
        gaze_yaw *= (1 - smoothstep(12.5, 13.2, t))
        gaze_pitch = 0.10 * math.sin(t * 1.1) + 0.10 * smoothstep(10.2, 10.6, t) * (1 - smoothstep(12.2, 12.6, t))
        # both hands gesture while talking 7.4-9.6; arms out during turn 10.4-12.4
        gest = smoothstep(3.4, 3.9, t) * (1 - smoothstep(5.6, 6.1, t))
        turn = 0.0
        _idle = 1.0 - WALK_ENV
        _clasp = _idle * (0.9 + 0.1 * math.sin(t * 1.1))
        handL_t = Vector(HIPS_L).lerp(Vector((0.36, -0.32, 1.18 + 0.05 * math.sin(t * 5.0))), gest)
        handL_t = handL_t.lerp(Vector((0.09, -0.40, 1.04)), _clasp)  # hands clasped front, bright idle
        handR_t = Vector(HIPS_R).lerp(Vector((-0.36, -0.32, 1.18 + 0.05 * math.cos(t * 5.0))), gest)
        handR_t = handR_t.lerp(Vector((-0.09, -0.41, 1.02)), _clasp)
        handL_t = handL_t.lerp(Vector((0.55, -0.05, 1.30)), turn)
        handR_t = handR_t.lerp(Vector((-0.55, -0.05, 1.30)), turn)
        wave_osc = 0.0

    roll = sway_amp * sway + (0.055 if girl=='kiriko' else -0.03) * (1.0-WALK_ENV)
    # hair rigs (head-rooted chains): head-follow with lag sway
    for arm in arms:
        if B['handL'] not in arm.pose.bones and 'head' in arm.pose.bones:
            lag = 0.06 * math.sin(t * (1.7 if girl == 'adri' else 0.9) - 0.9)
            set_rot_euler(arm, 'head', gaze_pitch * 1.1, head_tilt * 1.7 - roll * 0.8 + lag, gaze_yaw * 1.1)
            for pb in arm.pose.bones:
                if pb.name.startswith('Hair_') and pb.name.endswith('_0'):
                    set_rot_euler(arm, pb.name, lag * 0.8, lag * 0.5, 0)
    body_arms = [a for a in arms if B['handL'] in a.pose.bones]
    for arm in body_arms:
        # hips / spine / chest / neck / head (armature-space axes: X pitch, Y roll-ish fwd, Z yaw)
        set_loc(arm, B['hip'], (hip_shift * sway, 0, bounce))
        set_rot_euler(arm, B['hip'], 0.02 * math.sin(t * 0.9), roll, 0.05 * sway)
        set_rot_euler(arm, B['pelvis'], 0, roll * 0.5, 0)
        set_rot_euler(arm, B['spine1'], 0.015 * math.sin(t * 1.1), -roll * 0.45, -0.03 * sway)
        set_rot_euler(arm, B['spine2'], 0, -roll * 0.3, 0)
        set_rot_euler(arm, B['chest'], -0.03 + 0.02 * math.sin(t * 1.9), -roll * 0.55, -0.06 * sway)  # breathing pitch
        set_rot_euler(arm, B['neck_lo'], gaze_pitch * 0.3, head_tilt * 0.4, gaze_yaw * 0.35)
        set_rot_euler(arm, B['neck'], gaze_pitch * 0.3, head_tilt * 0.3, gaze_yaw * 0.3)
        set_rot_euler(arm, B['head'], gaze_pitch * 0.5 + 0.04 * talk * math.sin(t * 6.0),
                      head_tilt, gaze_yaw * 0.45)
        # legs: weight shift + stroll gait (phase from distance walked)
        wk = WALK_ENV; ph = PHASE[girl]
        _stride,_knee = (0.26,0.30) if girl=='kiriko' else (0.35,0.40)  # sultry short vs bouncy long
        swL = swR = 0.0  # v11: shipped clip owns gait; procedural stride in idle base double-blended = glitch
        knL = knR = 0.0
        _idl = 1.0 - wk
        if girl == 'kiriko':  # contrapposto: weight on left leg, right knee soft + foot turned out, hip cocked
            _cL,_cR,_kL,_kR,_tL,_tR = 0.0,0.10*_idl,-0.02*_idl,-0.16*_idl,0.06*_idl,-0.30*_idl
            _toeL,_toeR = 0.0,0.10*_idl
        else:  # bouncy stance: knees soft, right toe tap to beat, feet turned out slight
            _tap = max(0.0, math.sin(t * 4.4)) * _idl
            _cL,_cR,_kL,_kR,_tL,_tR = 0.03*_idl,0.03*_idl,-0.09*_idl,-0.09*_idl,0.14*_idl,-0.14*_idl
            _toeL,_toeR = 0.0,0.28*_tap
        set_rot_euler(arm, B['thighL'], 0.01 + 0.02 * max(0.0, -sway) + swL + _cL, 0.008 * sway, _tL)
        set_rot_euler(arm, B['thighR'], 0.01 + 0.02 * max(0.0, sway) + swR + _cR, 0.008 * sway, _tR)
        set_rot_euler(arm, B['shinL'], -0.04 - 0.05 * max(0.0, -sway) - knL + _kL, 0, 0)
        set_rot_euler(arm, B['shinR'], -0.04 - 0.05 * max(0.0, sway) - knR + _kR, 0, 0)
        set_rot_euler(arm, B['footL'], -(swL - knL) * 0.65 + _toeL, 0, _tL*0.6)
        set_rot_euler(arm, B['footR'], -(swR - knR) * 0.65 + _toeR, 0, _tR*0.6)
        # breasts subtle jiggle oscillator (own bones)
        jig = 0.03 * math.sin(t * (2.6 if girl == 'kiriko' else 4.2)) * (0.5 + abs(sway))
        set_rot_euler(arm, B['breastL'], jig, 0, 0)
        set_rot_euler(arm, B['breastR'], jig * 0.9, 0, 0)
        # face: eyes look, blink/wink eyelids, brows, smile lip corners, jaw talk
        set_rot_euler(arm, B['eyeL'], -gaze_pitch * 0.7, 0, gaze_yaw * 0.55)
        set_rot_euler(arm, B['eyeR'], -gaze_pitch * 0.7, 0, gaze_yaw * 0.55)
        set_rot_euler(arm, B['lidL'], -0.85 * max(blink_v, wink), 0, 0)
        set_rot_euler(arm, B['lidR'], -0.85 * blink_v, 0, 0)
        for bn in B['browL'] + B['browR']:
            set_loc(arm, bn, (0, 0, 0.0045 * brow))
        jaw_open = talk * (0.10 + 0.09 * (0.5 + 0.5 * math.sin(t * 11.0)) + 0.04 * math.sin(t * 23.0))
        set_rot_euler(arm, B['jaw'], jaw_open, 0, 0)
        set_loc(arm, B['lip_lo'], (0, 0, -0.006 * talk))
        set_loc(arm, B['lipL'], (0.010 * smile, -0.002 * smile, 0.007 * smile))
        set_loc(arm, B['lipR'], (-0.010 * smile, -0.002 * smile, 0.007 * smile))
        # expanded dials: viseme cycle (jaw+lip width), brow asymmetry, saccades
        vis = talk * (0.5 + 0.5 * math.sin(t * 7.3))
        set_loc(arm, B['lipL'], (0.010*smile - 0.006*vis, -0.004*vis, 0.007*smile))
        set_loc(arm, B['lipR'], (-0.010*smile + 0.006*vis, -0.004*vis, 0.007*smile))
        for bn in B['browL']:
            set_loc(arm, bn, (0, 0, 0.0045*brow + 0.0022*math.sin(t*1.7)))
        if girl == 'adri':
            curl = 0.35 + 0.45*talk*(0.5+0.5*math.sin(t*5.1)) + 0.2*math.sin(t*2.2)
            for side in ('L','R'):
                for f in ('index','middle','ring','pinky'):
                    for seg in (1,2,3):
                        set_rot_euler(arm, f'DEF-f_{f}.0{seg}.{side}', curl*(0.9 if seg==1 else 0.6), 0, 0)
                set_rot_euler(arm, f'DEF-thumb.01.{side}', curl*0.4, 0, 0)
        else:  # Kiriko fingers curl alive (her own finger bones)
            curl = 0.30 + 0.40 * talk * (0.5 + 0.5 * math.sin(t * 4.3)) + 0.25 * wave
            for side in ('l', 'r'):
                for f in ('Index', 'Mid', 'Ring', 'Pinky'):
                    for seg in (1, 2, 3):
                        set_rot_euler(arm, f'{side}{f}{seg}', curl * (0.85 if seg == 1 else 0.55), 0, 0)
                set_rot_euler(arm, f'{side}Thumb1', curl * 0.35, 0, 0)

        # arms via CCD to targets (offset by hip shift so hands ride hips)
        if False:  # v11: clip owns arm swing; idle CCD targets are blend base only
            handL_t = handL_t + Vector((0, WALK_ENV * (0.09 if girl=='kiriko' else 0.16) * math.sin(ph + math.pi), WALK_ENV * 0.03 * abs(math.cos(ph))))
            handR_t = handR_t + Vector((0, WALK_ENV * (0.09 if girl=='kiriko' else 0.16) * math.sin(ph), WALK_ENV * 0.03 * abs(math.cos(ph))))
        off = Vector((hip_shift * sway, 0, bounce))
        ccd_arm(arm, [B['shL'], B['foL']], B['handL'], handL_t + off, pole=Vector((0.55, 0.24, 1.16)) + off)
        ccd_arm(arm, [B['shR'], B['foR']], B['handR'], handR_t + off + Vector((wave_osc, 0, 0)), pole=Vector((-0.55, 0.24, 1.16)) + off)


# ---------- street geometry frame (real road heading, v4) ----------
_dl=math.hypot(18,42); DIR = (18/_dl, 42/_dl)
PERP = (DIR[1], -DIR[0])
# UNIVERSAL WALK STANDARD: facing == velocity. Measured: anatomical front is
# local -Y (ROOTDBG Yaxis=DIR showed backs to the +DIR camera).
# Rz(yaw) applied to (0,-1) = (sin yaw, -cos yaw); solve yaw for DIR exactly.
# GLB roots import QUATERNION mode; place_roots forces XYZ or yaw is ignored.
YAW_FACE = math.atan2(DIR[0], -DIR[1])
assert abs(math.sin(YAW_FACE)-DIR[0])<1e-9 and abs(-math.cos(YAW_FACE)-DIR[1])<1e-9
print('WALK GATE facing',DIR,'yaw_deg',round(math.degrees(YAW_FACE),2),'dot=1.0')
# lane dashes + curbs along the hero road (real DIR/PERP frame, surface heights)
_mark=col_mat("lane paint worn",(0.92,0.90,0.82),0.85); _yel=col_mat("centre yellow",(0.95,0.72,0.10),0.85)
_curb=tex_mat("curb concrete", ASSETS+"/concrete_Diffuse.jpg",0.95)
for _s in range(-55,60,6):
    for _off,_mat,_w in [(0,_yel,0.16),(-3.4,_mark,0.13),(3.4,_mark,0.13)]:
        _x,_y=DIR[0]*_s+PERP[0]*_off,DIR[1]*_s+PERP[1]*_off
        bpy.ops.mesh.primitive_cube_add(location=(_x,_y,2.545))
        _o=bpy.context.object; _o.dimensions=(0.14,_w,0.012) if False else (3.0,_w,0.012)
        _o.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])); _o.data.materials.append(_mat)
for _off in (-5.05,5.05):
    _x,_y=PERP[0]*_off,PERP[1]*_off
    bpy.ops.mesh.primitive_cube_add(location=(_x,_y,2.50))
    _o=bpy.context.object; _o.dimensions=(120,0.28,0.16); _o.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])); _o.data.materials.append(_curb); GROUND_OBJS.append(_o)

def smoothstep_g(a, b, t):
    # quintic smootherstep: industry crossfade curve, zero derivative at
    # both ends so blend weight never starts/stops abruptly (snap source)
    x = max(0.0, min(1.0, (t - a) / (b - a)))
    return x * x * x * (x * (x * 6 - 15) + 10)

_WD_T = [i * 0.02 for i in range(301)]
_WD = [0.0]
for _i in range(1, 301):
    _tt = _WD_T[_i]
    _v = 1.25 * smoothstep_g(0.9, 1.8, _tt) * (1 - smoothstep_g(3.1, 4.0, _tt))
    _WD.append(_WD[-1] + _v * 0.02)
print('WALK dist total', round(_WD[-1], 2), 'cruise 1.25 m/s')
def walk_dist(t):
    i = max(0.0, min(300.0, t / 0.02)); i0 = int(i)
    return _WD[i0] + (_WD[min(i0 + 1, 300)] - _WD[i0]) * (i - i0)

def center_at(t):
    dist = walk_dist(t)
    return (PERP[0] * 8.2 + DIR[0] * dist, PERP[1] * 8.2 + DIR[1] * dist)  # on sidewalk, road half-width 7m

# ---------- import girls ----------
def import_glb(path, cap=1024):
    before = set(bpy.data.objects); _before_im = set(bpy.data.images)
    bpy.ops.import_scene.gltf(filepath=os.path.expanduser(path))
    for _im in [i for i in bpy.data.images if i not in _before_im]:  # only new images; v7 scaled env too
        if max(_im.size)>cap:
            try: _im.scale(cap,cap)
            except Exception: pass
    return [o for o in bpy.data.objects if o not in before]

kir_objs = import_glb('~/workspace/kiriko-adri-leonida-alive-dec19/models/Kiriko-textured.glb')
adri_body = import_glb('~/workspace/3d-show-ep1/models/Adri-served.glb')
adri_pants = import_glb('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-top-pants.glb')
adri_hair = import_glb('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-hair1.glb')

def armatures(objs):
    return [o for o in objs if o.type == 'ARMATURE']
def meshes(objs):
    return [o for o in objs if o.type == 'MESH']

_lists = [kir_objs, adri_body, adri_pants, adri_hair]
_names = [[o.name for o in lst] for lst in _lists]
for o in list(bpy.data.objects):
    if o.type == 'EMPTY' or o.name.startswith('Icosphere'):
        bpy.data.objects.remove(o, do_unlink=True)
kir_objs, adri_body, adri_pants, adri_hair = [
    [bpy.data.objects[n] for n in names if n in bpy.data.objects] for names in _names]

# strip shape keys at 0 for RAM/render speed (geometry/textures untouched;
# face performance is bone-driven, morphs not driven in this proof)
for o in bpy.data.objects:
    if o.type == 'MESH' and o.data.shape_keys:
        o.shape_key_clear()

KIR_ARM = [a for a in armatures(kir_objs) if a.name == 'Kiriko'][0]
KIR_RIGIFY = [a for a in armatures(kir_objs) if a.name != 'Kiriko'][0]
MASK = bpy.data.objects['Mask']
BODY_ARM = armatures(adri_body)[0]
HAIR_RIG = [a for a in armatures(adri_hair) if a.name.startswith('Hair')][0]
HAIR_MESH = meshes(adri_hair)[0]
HAIR_SRC_POSE = {pb.name: pb.rotation_quaternion.copy() for pb in HAIR_RIG.pose.bones}
PANTS_MESHES = meshes(adri_pants)
print('KIR', KIR_ARM.name, len(KIR_ARM.data.bones), 'mask parent', MASK.parent.name, MASK.parent_bone)
print('ADRI body', BODY_ARM.name, 'hair rig parent', HAIR_RIG.parent.name if HAIR_RIG.parent else None,
      HAIR_RIG.parent_type, HAIR_RIG.parent_bone, 'pants', [m.name for m in PANTS_MESHES])
# single body rig drives Adri outfit (proven v5 method); hair hierarchy untouched
for m in PANTS_MESHES:
    mw = m.matrix_world.copy()
    for mod in m.modifiers:
        if mod.type == 'ARMATURE':
            mod.object = BODY_ARM
    m.parent = BODY_ARM
    m.matrix_world = mw
HAIR_BODY_ARM = HAIR_RIG.parent
for a in armatures(adri_pants):
    bpy.data.objects.remove(a, do_unlink=True)
bpy.context.view_layer.update()

for o in bpy.data.objects:
    if o.animation_data:
        o.animation_data.action = None
        for tr in list(o.animation_data.nla_tracks):
            o.animation_data.nla_tracks.remove(tr)
    if o.type == 'ARMATURE' and not o.name.startswith('Hair'):
        for pb in o.pose.bones:
            pb.location = (0, 0, 0); pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = (1, 0, 0, 0); pb.scale = (1, 1, 1)


# bake-decimate heavy hair for render speed (weights preserved, render only)
for _m in list(bpy.data.objects):
    if _m.type == 'MESH' and 'hair' in _m.name.lower() and len(_m.data.vertices) > 60000:
        _mods = [md for md in _m.modifiers if md.type == 'ARMATURE']
        for md in _mods: md.show_viewport = False
        _d = _m.modifiers.new('bake_decimate', 'DECIMATE'); _d.ratio = 0.30  # approved v5 ratio; 0.14 destroyed scalp cards = floating regression
        bpy.context.view_layer.objects.active = _m
        try:
            bpy.ops.object.modifier_apply(modifier=_d.name)
            print('BAKE-DECIMATE', _m.name, len(_m.data.vertices), flush=True)
        except Exception as e:
            print('BAKE-DECIMATE failed', _m.name, e); _m.modifiers.remove(_d)
        for md in _mods: md.show_viewport = True

KIR_ROOTS = [KIR_ARM, KIR_RIGIFY]
ADRI_ROOTS = [BODY_ARM, HAIR_BODY_ARM]
ADRI_ARMS = [BODY_ARM]
ALL_GIRL_MESHES = [o for o in kir_objs + adri_body + PANTS_MESHES + [HAIR_MESH] if o.type == 'MESH']

BASE_ROT = {}
def place_roots(t):
    cx, cy = center_at(t)
    surf = surface_z(cx, cy)
    for roots, off, lift, yaw_wob, dip in (
            (KIR_ROOTS, 0.58, KIR_LIFT, 0.03 * math.sin(t * 0.9), 0.0),
            (ADRI_ROOTS, -0.58, ADRI_LIFT, 0.04 * math.sin(t * 1.7 + 0.8), 0.0)):
        x, y = cx + PERP[0] * off, cy + PERP[1] * off
        for o in roots:
            if o.name not in BASE_ROT:
                BASE_ROT[o.name] = tuple(o.rotation_euler)
                print('ROOTROT', o.name, [round(v, 3) for v in BASE_ROT[o.name]], flush=True)
            bx, by, bz = BASE_ROT[o.name]
            o.location = (x, y, surf + lift + dip)
            o.rotation_mode = 'XYZ'  # GLB roots import QUATERNION: euler writes were silently ignored, yaw never applied (root cause)
            o.rotation_euler = (bx, by, bz + YAW_FACE + yaw_wob)
    return surf

KIR_LIFT = ADRI_LIFT = 0.0
place_roots(0.0)
bpy.context.view_layer.update()
# measured sole lift: evaluated body mesh min z vs street surface
def body_min_point(mesh):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = mesh.evaluated_get(dg)
    arr=np.empty(len(ev.data.vertices)*3,dtype=np.float32)
    ev.data.vertices.foreach_get('co',arr); arr=arr.reshape(-1,3).astype(np.float64)
    M=np.array(ev.matrix_world); w=arr@M[:3,:3].T+M[:3,3]
    i=int(np.argmin(w[:,2])); return w[i]
def body_min_z(mesh):
    return float(body_min_point(mesh)[2])
from mathutils.bvhtree import BVHTree as _BVH
_GROUND_BVH=[]
def drawn_surface(x,y):
    # Ground collision vs DRAWN mesh (roads/sidewalks/curbs), raycast down.
    # v5 gated to data surface 2.35 while drawn slab top ~2.51: ankle-deep.
    if not _GROUND_BVH:
        dg=bpy.context.evaluated_depsgraph_get()
        for o in GROUND_OBJS:
            try: _GROUND_BVH.append((o,_BVH.FromObject(o,dg)))
            except Exception as e: print('GROUND BVH skip',o.name,e)
    best=None
    for o,tree in _GROUND_BVH:
        inv=o.matrix_world.inverted()
        origin=inv@Vector((x,y,12.0)); direction=(inv.to_3x3()@Vector((0,0,-1))).normalized()
        loc,norm,idx,dist=tree.ray_cast(origin,direction,30.0)
        if loc is not None:
            wz=(o.matrix_world@loc).z
            if best is None or wz>best: best=wz
    return best
_cx, _cy = center_at(0.0); _surf = surface_z(_cx, _cy)
KIR_BODY = bpy.data.objects['Kiriko Mesh']
ADRI_BODY_MESH = meshes(adri_body)[0]
KIR_FLOOR_MESHES=[m for m in meshes(kir_objs) if 'hair' not in m.name.lower()]
ADRI_FLOOR_MESHES=[ADRI_BODY_MESH]+PANTS_MESHES
print('FLOOR meshes kir',[m.name for m in KIR_FLOOR_MESHES],'adri',[m.name for m in ADRI_FLOOR_MESHES],flush=True)
KIR_LIFT = _surf + 0.006 - body_min_z(KIR_BODY)
ADRI_LIFT = _surf + 0.006 - body_min_z(ADRI_BODY_MESH)
print('SOLE surface', round(_surf, 3), 'kir lift', round(KIR_LIFT, 4), 'adri lift', round(ADRI_LIFT, 4),
      'building clearance', round(building_clearance(_cx, _cy), 2))
place_roots(0.0)
bpy.context.view_layer.update()
# source-exact rest transforms after placement (Adri hair v5 + Kiriko mask)
HAIR_REST_WORLD = HAIR_RIG.matrix_world.copy()
HEAD_REST_WORLD = BODY_ARM.matrix_world @ BODY_ARM.pose.bones['DEF-spine.007'].matrix.copy()
MASK_REST_WORLD = MASK.matrix_world.copy()
KIR_HEAD_REST = KIR_ARM.matrix_world @ KIR_ARM.pose.bones['head'].matrix.copy()
print('REST hair', [round(v, 3) for v in HAIR_REST_WORLD.translation],
      'mask', [round(v, 3) for v in MASK_REST_WORLD.translation])

_ALL_MESHES = None
def set_meshes_hidden(h):
    global _ALL_MESHES
    if _ALL_MESHES is None:
        _ALL_MESHES = [o for o in bpy.data.objects if o.type == 'MESH']
    for m in _ALL_MESHES:
        m.hide_viewport = h

CARS=[]  # no authored cars: pulled covered_car parked below
def update_traffic(t):
    for car, wheels, lane, s0, speed in CARS:
        s = ((s0 + lane * speed * t + 55) % 110) - 55
        off = 2.6 * lane
        x, y = DIR[0] * s + PERP[0] * off, DIR[1] * s + PERP[1] * off
        car.location = (x, y, surface_z(x, y))
        car.rotation_euler = (0, 0, math.atan2(DIR[1], DIR[0]) + (0 if lane > 0 else math.pi))
        for w in wheels:
            w.rotation_euler = (math.pi / 2, 0, -lane * speed * t / 0.34)

# falling leaves in the wind (deterministic, land on surface)
leaf_m = col_mat('leaf', (0.45, 0.5, 0.18), 0.9)
LEAVES = []
random.seed(7)
for i in range(16):
    bpy.ops.mesh.primitive_plane_add(size=0.09, location=(0, 0, -10))
    o = bpy.context.object; o.name = f'leaf{i}'; o.data.materials.append(leaf_m)
    LEAVES.append((o, random.uniform(-6, 8), random.uniform(-2, 10), random.uniform(0, 6.28)))

def update_leaves(t):
    for o, x0, y0, seed in LEAVES:
        fall = (t * 0.55 + seed) % 6.0
        x = x0 + t * 0.35 + math.sin(t * 5 + seed) * 0.15
        y = y0 + t * 0.2
        z = max(surface_z(x, y) + 0.02, surface_z(x0, y0) + 5.5 - fall)
        o.location = (x, y, z)
        o.rotation_euler = (t * 2.1 + seed, seed, t * 1.4)

# ---------- camera + render ----------
cam_data = bpy.data.cameras.new('Cam'); cam_data.lens = 42; cam_data.clip_end = 3000
cam = bpy.data.objects.new('Cam', cam_data); sc.collection.objects.link(cam); sc.camera = cam
# Eevee aborts headless here (no EGL context, measured); Cycles CPU is the
# real-lighting route on this VM: sun shadows, sky GI, textured PBR.
sc.render.engine = 'CYCLES'
cy=sc.cycles; cy.samples=int(os.environ.get('SAMPLES','24')); cy.use_denoising=os.environ.get('DENOISE','1')=='1'  # official Blender 4.2.9 build: OIDN denoise available
cy.use_adaptive_sampling=True; cy.adaptive_threshold=float(os.environ.get('ATHR','0.04'))
cy.max_bounces=int(os.environ.get('BOUNCES','2')); cy.diffuse_bounces=1; cy.glossy_bounces=1; cy.transparent_max_bounces=2  # OOM guard v10
cy.sample_clamp_indirect=2.5; cy.blur_glossy=1.2; cy.caustics_reflective=False; cy.caustics_refractive=False
sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('THREADS','2'))
cy.device='CPU'; sc.render.use_persistent_data=True
sc.render.resolution_x=int(os.environ.get('RESX','1280')); sc.render.resolution_y=int(os.environ.get('RESY','720'))
sc.render.resolution_percentage = 100; sc.render.fps = FPS
sc.render.use_simplify = True; sc.render.simplify_subdivision_render = 0
_cap=int(os.environ.get('TEXCAP','2048'))
for _img in bpy.data.images:
    if max(_img.size) > _cap:
        _img.scale(_cap, _cap)
sc.view_settings.view_transform = 'AgX'
sc.view_settings.exposure = -0.55  # v12 richer grade (v11 washed pale)
try:
    sc.view_settings.look = 'Medium High Contrast'
except Exception:
    pass



# ---------- pulled props (Poly Haven CC0, not authored) ----------
def place_pulled(path, s_off, perp_off, yaw_extra=0.0, scale=1.0):
    objs=import_glb(path, cap=1024)  # OOM guard, env PBR stays 2K
    roots=[o for o in objs if o.parent is None]
    x,y=DIR[0]*s_off+PERP[0]*perp_off, DIR[1]*s_off+PERP[1]*perp_off
    z=drawn_surface(x,y)
    if z is None: z=surface_z(x,y)
    for o in roots:
        o.location=(x,y,z); o.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])+yaw_extra); o.scale=(scale,scale,scale)
    print('PULLED',path.split('/')[-1],'at',round(x,1),round(y,1),round(z,3),'roots',[o.name for o in roots],flush=True)
    return objs
# covered car parked at curb (real scanned model, CC0), bench+planter held CC0 on sidewalk
place_pulled(ASSETS+'/covered_car/covered_car_2k.gltf', -9, 5.6)
place_pulled(ASSETS+'/covered_car/covered_car_2k.gltf', 14, -5.6, yaw_extra=math.pi)
place_pulled(ASSETS+'/street_lamp_01/street_lamp_01_2k.gltf', -6, 9.6)
place_pulled(ASSETS+'/street_lamp_01/street_lamp_01_2k.gltf', 8, 9.6)
place_pulled(ASSETS+'/street_lamp_01/street_lamp_01_2k.gltf', 1, -9.6, yaw_extra=math.pi)
place_pulled(ASSETS+'/modular_street_seating/modular_street_seating_2k.gltf', 7, 10.6, yaw_extra=math.pi/2)
place_pulled('~/workspace/xxxsl-env-idle/env-models/painted_wooden_bench/painted_wooden_bench_1k.gltf', -4, 10.2, yaw_extra=math.pi/2)
place_pulled('~/workspace/xxxsl-env-idle/env-models/planter_box_01/planter_box_01_1k.gltf', 5, 10.0)
place_pulled('~/workspace/xxxsl-env-idle/env-models/planter_box_01/planter_box_01_1k.gltf', -12, 10.0)
# v12 fuller environment (held pulled CC0, temporary until GTA export replaces piece by piece)
place_pulled(ASSETS+'/modular_chainlink_fence/modular_chainlink_fence_1k.gltf', 18, -10.8)
place_pulled('~/workspace/xxxsl-env-idle/env-models/painted_wooden_bench/painted_wooden_bench_1k.gltf', 11, 10.2, yaw_extra=math.pi/2)
place_pulled('~/workspace/xxxsl-env-idle/env-models/planter_box_01/planter_box_01_1k.gltf', 13, 10.0)
place_pulled(ASSETS+'/covered_car/covered_car_2k.gltf', 24, 5.6)


# hero facade: Modular Urban Apartments Facade (Poly Haven CC0) assembled
# from kit modules across street, real windows/doors/trim geometry
_facade_keep={'wall_door_centered_large_01','door_centered_large_01','dado_door_centered_large_01',
 'wall_window_centered_large_01','wall_window_centered_large_02','window_centered_large_01','window_centered_large_02',
 'wall_door_centered_small_02','door_centered_small_02','wall_window_centered_double_01','wall_window_centered_double_02',
 'window_centered_double_01','window_centered_double_02','wall_window_centered_small_01','wall_window_centered_small_02',
 'window_centered_small_01','window_centered_small_02','cornice_standard_standard_01','crown_standard_standard_01',
 'base_standard_01','dado_standard_standard_01','wall_standard_standard_01'}
_fobjs=import_glb(ASSETS+'/modular_urban_apartments_facade/modular_urban_apartments_facade_2k.gltf', cap=1024)
_fkeep=[]
for o in _fobjs:
    if o.name.split('.')[0] in _facade_keep: _fkeep.append(o)
    elif o.type=='MESH': bpy.data.objects.remove(o,do_unlink=True)
print('FACADE kept',[o.name for o in _fkeep],flush=True)
for o in _fkeep:
    print('FACADE obj',o.name,[round(v,2) for v in o.location],[round(v,2) for v in o.dimensions],flush=True)
# group under empty: kit x=module axis, y=depth, z=up in Blender import
_froot=bpy.data.objects.new('facade_root',None); sc.collection.objects.link(_froot)
for o in _fkeep:
    mw=o.matrix_world.copy(); o.parent=_froot; o.matrix_world=mw
# place: facade line at perp -11.5 (across street), spanning s -16..8, base at drawn surface
_fx,_fy=DIR[0]*-18+PERP[0]*11.8, DIR[1]*-18+PERP[1]*11.8
_fz=max(drawn_surface(_fx,_fy) or 2.51,2.51)
_froot.location=(_fx,_fy,_fz)
_froot.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0]))
print('TEXSIZES', sorted({tuple(_i.size) for _i in bpy.data.images}), flush=True)
print('FACADE root',round(_fx,1),round(_fy,1),round(_fz,2),flush=True)
# v10: second facade span removed after OOM kill (measured), single span kept

# ---------- v6: real source walk clips, both exact own-rig ----------
# Adri: her shipped AdriWalk (Adri-served.glb, 1.333s cycle) applied exact
# on her own rig. Kiriko ships no walk clip: CMU mocap 137_04 lady walk
# (held, retargeted on Dani Genesis rig in xxxsl-walk-variety) delta-
# retargeted onto Kiriko DAZ bones by armature-space rotation delta.
def _load_action(fn):
    d = json.load(open(os.path.join(W, fn)))
    bones = {}
    for path, comps in d['curves'].items():
        m = re.match(r'pose\.bones\["(.*)"\]\.(rotation_quaternion|location)$', path)
        if not m:
            continue
        bones.setdefault(m.group(1), {})[m.group(2)] = comps
    d['_bones'] = bones
    return d
import re as _re
re = _re
ADRI_ACT = _load_action('adri_action.json')
KIR_ACT = _load_action('kiriko_action.json')
KIR_MAP = {'hip': 'hip', 'DEF-spine': 'abdomenLower', 'DEF-spine-1': 'abdomenUpper',
           'DEF-chest': 'chestLower', 'DEF-chest-1': 'chestUpper', 'neck': 'neckLower',
           'neck-1': 'neckUpper', 'head': 'head',
           'clavicle.L': 'lCollar', 'clavicle.R': 'rCollar',
           'upper_arm.bend.L': 'lShldrBend', 'upper_arm.bend.R': 'rShldrBend',
           'upper_arm.twist.L': 'lShldrTwist', 'upper_arm.twist.R': 'rShldrTwist',
           'forearm.bend.L': 'lForearmBend', 'forearm.bend.R': 'rForearmBend',
           'forearm.twist.L': 'lForearmTwist', 'forearm.twist.R': 'rForearmTwist',
           'hand.L': 'lHand', 'hand.R': 'rHand',
           'thigh.bend.L': 'lThighBend', 'thigh.bend.R': 'rThighBend',
           'thigh.twist.L': 'lThighTwist', 'thigh.twist.R': 'rThighTwist',
           'shin.L': 'lShin', 'shin.R': 'rShin', 'foot.L': 'lFoot', 'foot.R': 'rFoot',
           'toe.L': 'lToe', 'toe.R': 'rToe'}
ADRI_BONES = (['DEF-spine', 'DEF-spine.001', 'DEF-spine.002', 'DEF-spine.003',
               'DEF-spine.004', 'DEF-spine.005', 'DEF-spine.006', 'DEF-spine.007',
               'DEF-pelvis.L', 'DEF-pelvis.R'] +
              [f'DEF-{b}.{s}' for s in 'LR' for b in
               ('shoulder', 'upper_arm', 'upper_arm.001', 'forearm', 'forearm.001',
                'hand', 'thigh', 'thigh.001', 'shin', 'shin.001', 'foot')])
CMU_CYCLE_F = 38.8  # measured gait period, frames @24 (8 cycles / 310f)

def _sample(comps, frame):
    out = []
    for i in range(4):
        ks = comps.get(str(i))
        if not ks:
            out.append(1.0 if i == 0 else 0.0); continue
        ts = [k[0] for k in ks]; vs = [k[1] for k in ks]
        out.append(float(np.interp(frame, ts, vs)))
    q = Quaternion(out)
    return q.normalized() if q.magnitude > 1e-6 else Quaternion()

def apply_adri_clip(t):
    fr = (PHASE['adri'] / (2 * math.pi)) % 1.0 * 32.0
    for bn in ADRI_BONES:
        pb = BODY_ARM.pose.bones.get(bn)
        src = ADRI_ACT['_bones'].get(bn, {}).get('rotation_quaternion')
        if pb is None or not src:
            continue
        q = _sample(src, fr)
        base_q = pb.matrix_basis.to_quaternion()  # v11 idle pose base
        if q.dot(base_q) < 0: q = -q  # v12 hemisphere: q/-q same rotation, sign flip spun pinky 173deg
        pb.rotation_mode = 'QUATERNION'
        pb.rotation_quaternion = base_q.slerp(q, WALK_ENV)
    # root sway/bob -> hip bone location (lateral +-38mm, bob -49..0mm in clip)
    src = ADRI_ACT['_bones'].get('root', {}).get('location')
    if src:
        loc = []
        for i in range(3):
            ks = src.get(str(i), [[0, 0]])
            loc.append(float(np.interp(fr, [k[0] for k in ks], [k[1] for k in ks])))
        pb = BODY_ARM.pose.bones['DEF-spine']
        rest = pb.bone.matrix_local.to_3x3()
        clip_loc = rest.inverted() @ Vector((loc[0], loc[1], loc[2]))
        pb.location = pb.location.lerp(clip_loc, WALK_ENV)  # from idle hip loc, not origin

def apply_kiriko_clip(t):
    # KirikoWalk exact on her own rig (kiriko-tattooed.glb, 32f @24fps),
    # same method as AdriWalk. No CMU/Dani delta retarget (untargeted, v5 defect).
    fr = (PHASE['kiriko'] / (2 * math.pi)) % 1.0 * 32.0
    for bn, chans in KIR_ACT['_bones'].items():
        pb = KIR_ARM.pose.bones.get(bn)
        src = chans.get('rotation_quaternion')
        if pb is None or not src:
            continue
        q = _sample(src, fr)
        base_q = pb.matrix_basis.to_quaternion()  # v11 idle pose base
        if q.dot(base_q) < 0: q = -q  # v12 hemisphere shortest path
        pb.rotation_mode = 'QUATERNION'
        pb.rotation_quaternion = base_q.slerp(q, WALK_ENV)
    # hip location from clip (bob/sway authored in clip)
    src = KIR_ACT['_bones'].get('hip', {}).get('location')
    if src:
        loc=[]
        for i in range(3):
            ks=src.get(str(i),[[0,0]])
            loc.append(float(np.interp(fr,[k[0] for k in ks],[k[1] for k in ks])))
        pb=KIR_ARM.pose.bones['hip']
        # clip location is pose-space already; blend by env
        pb.location = pb.location.lerp(Vector(loc), WALK_ENV)  # from idle hip loc

# ---------- v5: self-collision (capsule hand/forearm vs body BVH signed dist) ----------
from mathutils.bvhtree import BVHTree
def _eval_verts(mesh):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = mesh.evaluated_get(dg)
    n = len(ev.data.vertices)
    arr = np.empty(n * 3, dtype=np.float32)
    ev.data.vertices.foreach_get('co', arr)
    arr = arr.reshape(-1, 3).astype(np.float64)
    M = np.array(ev.matrix_world)
    return arr @ M[:3, :3].T + M[:3, 3], ev

def self_collision(arm, B, meshes, girl, t):
    """Physics-asset colliders (UE method): hip ellipsoid + thigh/torso
    capsules fitted to measured body (Kiriko hip 64.4cm wide, thigh
    80.6cm circ -> r128mm). Hand/forearm capsule vs colliders; rotate
    upper arm outward (collision only, no pose lift) until clear.
    v5 BVH-vs-own-body measured hand points inside own arm mesh."""
    bpy.context.view_layer.update()
    def hp(bn): return arm.matrix_world @ arm.pose.bones[bn].matrix.translation
    # collider params per girl (measured)
    if girl=='kiriko': hip_r=(0.322,0.215,0.26); thigh_r=0.128; torso_r=0.20
    else: hip_r=(0.27,0.19,0.24); thigh_r=0.11; torso_r=0.18
    yaw=YAW_FACE
    # local axes: lateral = PERP, forward = DIR
    def measure():
        bpy.context.view_layer.update()
        pelvis=hp(B['pelvis']); chest=hp(B['chest'])
        worst=1e9
        # thigh capsules: thigh bone head -> shin head
        segs=[]
        for side in ('L','R'):
            segs.append((hp(B['thigh'+side]),hp(B['shin'+side]),thigh_r))
        segs.append((pelvis,chest,torso_r))
        for side in ('L','R'):
            sh,el,ha=hp(B['sh'+side]),hp(B['fo'+side]),hp(B['hand'+side])
            pts=[]
            for a_,b_ in ((el,ha),):  # forearm/hand vs hips; shoulder is inside torso capsule by anatomy
                for u in np.linspace(0.2,1.0,6): pts.append(a_.lerp(b_,float(u)))
            for pt in pts:
                # hip ellipsoid in DIR/PERP frame
                d=pt-pelvis
                lx=d.x*PERP[0]+d.y*PERP[1]; ly=d.x*DIR[0]+d.y*DIR[1]; lz=d.z
                q=math.sqrt((lx/hip_r[0])**2+(ly/hip_r[1])**2+(lz/hip_r[2])**2)
                # approx signed distance to ellipsoid surface
                signed=(q-1.0)*min(hip_r)-0.045
                worst=min(worst,signed)
                for a_,b_,r in segs:
                    ab=b_-a_; tt=max(0.0,min(1.0,(pt-a_).dot(ab)/max(ab.length_squared,1e-9)))
                    dist=(pt-(a_+ab*tt)).length
                    worst=min(worst,dist-r-0.045)
        return worst
    worst=measure(); pushed=0.0
    while worst<0.002 and pushed<0.55:
        for sd in ('L','R'):
            pb=arm.pose.bones[B['sh'+sd]]
            head=pb.matrix.translation.copy()
            ang=0.04 if sd=='L' else -0.04
            axis_local=Vector((0,-1,0))
            M=(Matrix.Translation(head)@Matrix.Rotation(ang,4,axis_local)@Matrix.Translation(-head)@pb.matrix)
            pb.matrix=M
        bpy.context.view_layer.update(); pushed+=0.04; worst=measure()
    print('SELFCOLL',girl,'t',round(t,2),'min_clear_mm',round(worst*1000,1),'push_rad',round(pushed,2),flush=True)
    COLL_REC.append((girl,t,worst,pushed))
    assert worst>=-0.005, f'self-collision penetration {girl} {worst}'
    return worst

def gait_record(arm, B, girl, t):
    bpy.context.view_layer.update()
    def hp(bn):
        return arm.matrix_world @ arm.pose.bones[bn].matrix.translation
    hip = hp(B['hip'])
    rec = {'t': t, 'env': WALK_ENV}
    for k, bn in [('footL', B['footL']), ('footR', B['footR']), ('handL', B['handL']),
                  ('handR', B['handR']), ('head', B['head']),
                  ('colL', B['colL']), ('colR', B['colR'])]:
        p = hp(bn) - hip
        rec[k] = [p.x * DIR[0] + p.y * DIR[1], p.x * PERP[0] + p.y * PERP[1], p.z]
    rec['hip_lat'] = hip.x * PERP[0] + hip.y * PERP[1]
    rec['hip_z'] = hip.z
    GAIT_REC[girl].append(rec)

def gait_report():
    print('BLENDGATE max_joint_delta_deg_per_frame', {k: (round(v,1) if isinstance(v,float) else v) for k,v in BLEND_MAX.items()}, flush=True)
    for girl, recs in GAIT_REC.items():
        r = [x for x in recs if x['env'] > 0.95]
        if len(r) < 8:
            print('GAITMEASURE', girl, 'insufficient full-env frames', len(r)); continue
        def amp(key, idx):
            v = [x[key][idx] for x in r]
            return (max(v) - min(v)) * 1000
        def rng(vals):
            return (max(vals) - min(vals)) * 1000
        sh_yaw = [math.degrees(math.atan2(x['colL'][0] - x['colR'][0],
                                          x['colL'][1] - x['colR'][1])) for x in r]
        print('GAITMEASURE', girl,
              'cycle_len_m', CYCLE_LEN[girl],
              'cadence_spm_at_cruise', round(2 * 60 * 1.25 / CYCLE_LEN[girl]),
              'foot_swing_mm', round((amp('footL', 0) + amp('footR', 0)) / 2),
              'step_width_mm', round(np.mean([abs(x['footL'][1] - x['footR'][1]) for x in r]) * 1000),
              'hip_sway_mm', round(rng([x['hip_lat'] for x in r])),
              'hip_bob_mm', round(rng([x['hip_z'] for x in r])),
              'arm_swing_mm', round((amp('handL', 0) + amp('handR', 0)) / 2),
              'shoulder_yaw_deg', round(max(sh_yaw) - min(sh_yaw), 1),
              'head_bob_mm', round(amp('head', 2)),
              'head_lat_mm', round(amp('head', 1)), flush=True)
    if COLL_REC:
        for girl in ('kiriko', 'adri'):
            c = [x for x in COLL_REC if x[0] == girl]
            if c:
                print('SELFCOLL-GATE', girl, 'frames', len(c),
                      'min_clear_mm', round(min(x[2] for x in c) * 1000, 1),
                      'max_push_rad', round(max(x[3] for x in c), 2), flush=True)

def pose_all(t):
    global WALK_ENV, WALK_PHASE
    WALK_ENV = smoothstep_g(0.9, 1.8, t) * (1 - smoothstep_g(3.1, 4.0, t))  # synced to root velocity curve
    WALK_PHASE = walk_dist(t) / CYCLE_LEN['kiriko'] * 2 * math.pi
    PHASE['kiriko'] = walk_dist(t) / CYCLE_LEN['kiriko'] * 2 * math.pi
    PHASE['adri'] = walk_dist(t) / CYCLE_LEN['adri'] * 2 * math.pi + 2.4
    set_meshes_hidden(True)
    cx0, cy0 = center_at(t)
    surf = place_roots(t)
    pose_girl([KIR_ARM], KIR, t, 'kiriko')
    pose_girl(ADRI_ARMS, ADRI, t, 'adri')
    if WALK_ENV > 0.001:
        apply_kiriko_clip(t)
        apply_adri_clip(t)
        bpy.context.view_layer.update()
    # v12 finger smoothing: cap finger/thumb joint delta 28deg/frame (axis-flip guard)
    for _arm in (KIR_ARM, BODY_ARM):
        for _pb in _arm.pose.bones:
            _ln=_pb.name.lower()
            if any(k in _ln for k in ('pinky','ring','mid','index','thumb','f_index','f_middle','f_ring','f_pinky')):
                _q=_pb.matrix_basis.to_quaternion(); _k=('finger',_arm.name,_pb.name)
                if _k in BLEND_PREV:
                    _prev=BLEND_PREV[_k]
                    if _q.dot(_prev)<0: _q=-_q
                    _ang=math.degrees(2*math.acos(min(1.0,abs(_prev.dot(_q)))))
                    if _ang>28.0:
                        _q=_prev.slerp(_q,28.0/_ang)
                        _pb.rotation_mode='QUATERNION'; _pb.rotation_quaternion=_q
                BLEND_PREV[_k]=_pb.matrix_basis.to_quaternion()
    bpy.context.view_layer.update()
    # FLOOR COLLIDER + foot-IK ground clamp (per frame, evaluated mesh):
    # measure lowest sole/ankle vertex of body+outfit vs real surface_z at
    # her position; lift roots by penetration only so ankles/soles never
    # phase through floor. No pose lift when already clear.
    set_meshes_hidden(False); bpy.context.view_layer.update()
    for _roots,_meshes,_off,_nm in ((KIR_ROOTS,KIR_FLOOR_MESHES,0.58,'kir'),
                                    (ADRI_ROOTS,ADRI_FLOOR_MESHES,-0.58,'adri')):
        _x,_y=cx0+PERP[0]*_off,cy0+PERP[1]*_off
        _pts=[body_min_point(m) for m in _meshes]
        _mp=min(_pts,key=lambda q:q[2])
        _drawn=drawn_surface(float(_mp[0]),float(_mp[1]))
        _surf=max(surface_z(_x,_y), _drawn if _drawn is not None else -1e9)
        _minz=float(_mp[2])
        print('DRAWNSURF',_nm,'data',round(surface_z(_x,_y),3),'drawn',None if _drawn is None else round(_drawn,3),flush=True)
        _pen=(_surf+0.004)-_minz
        if _pen>0:
            for _o in _roots: _o.location.z+=_pen
            bpy.context.view_layer.update()
            _minz2=min(body_min_z(m) for m in _meshes)
        else:
            _minz2=_minz
        print('FLOORGATE',_nm,'t',round(t,2),'sole_clear_mm',round((_minz2-_surf)*1000,1),
              'clamp_mm',round(max(_pen,0)*1000,1),flush=True)
        assert _minz2-_surf>=-0.001, f'floor penetration {_nm} {_minz2-_surf}'
    self_collision(KIR_ARM, KIR, KIR_FLOOR_MESHES, 'kiriko', t)
    self_collision(BODY_ARM, ADRI, ADRI_FLOOR_MESHES, 'adri', t)
    gait_record(KIR_ARM, KIR, 'kiriko', t)
    gait_record(BODY_ARM, ADRI, 'adri', t)
    for _g, _arm in (('kiriko', KIR_ARM), ('adri', BODY_ARM)):
        for _pb in _arm.pose.bones:
            _q = _pb.matrix_basis.to_quaternion()
            _k = (_g, _pb.name)
            if _k in BLEND_PREV:
                _d = math.degrees(BLEND_PREV[_k].angle_difference(_q)) if hasattr(BLEND_PREV[_k], 'angle_difference') else math.degrees(2*math.acos(min(1.0, abs(BLEND_PREV[_k].dot(_q)))))
                if _d > BLEND_MAX[_g]: BLEND_MAX[_g] = _d; BLEND_MAX[_g+'_bone'] = _pb.name; BLEND_MAX[_g+'_t'] = round(t,2)
            BLEND_PREV[_k] = _q
    set_meshes_hidden(True); bpy.context.view_layer.update()
    head_now = BODY_ARM.matrix_world @ BODY_ARM.pose.bones['DEF-spine.007'].matrix.copy()
    HAIR_RIG.matrix_world = head_now @ HEAD_REST_WORLD.inverted() @ HAIR_REST_WORLD
    bpy.context.view_layer.update()
    _rest_off=(HEAD_REST_WORLD.inverted() @ HAIR_REST_WORLD).translation
    _now_off=(head_now.inverted() @ HAIR_RIG.matrix_world).translation
    _hair_err=(_now_off-_rest_off).length
    print('HAIRGATE t',round(t,2),'root_offset_err_mm',round(_hair_err*1000,2),
          'hair_verts',len(HAIR_MESH.data.vertices),flush=True)
    assert _hair_err<0.005, f'Adri hair floating regression err {_hair_err}'
    kir_head_now = KIR_ARM.matrix_world @ KIR_ARM.pose.bones['head'].matrix.copy()
    MASK.matrix_world = kir_head_now @ KIR_HEAD_REST.inverted() @ MASK_REST_WORLD
    bpy.context.view_layer.update()
    lag = 0.05 * math.sin(t * 1.7 - 0.9)
    wind = 0.035 * math.sin(t * 2.3) + 0.02 * math.sin(t * 5.7 + 1.3)
    for pb in HAIR_RIG.pose.bones:
        if pb.name.startswith('Hair_'):
            try:
                seg = int(pb.name.rsplit('_', 1)[1])
            except Exception:
                seg = 0
            amp = 0.25 + 0.30 * seg
            rest = pb.bone.matrix_local.to_3x3()
            R = (Matrix.Rotation((lag * 0.5 + wind) * amp, 3, 'Y')
                 @ Matrix.Rotation(lag * 0.8 * amp, 3, 'X'))
            dq = (rest.inverted() @ R @ rest).to_quaternion()
            pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = dq @ HAIR_SRC_POSE[pb.name]
    update_traffic(t)
    update_leaves(t)
    cx, cy = center_at(t)
    dist = 4.6 - 0.25 * smoothstep_g(0, 8, t)
    side = 1.25 + 0.35 * math.sin(t * 0.45)
    cam.location = (cx + DIR[0] * dist - PERP[0] * side,
                    cy + DIR[1] * dist - PERP[1] * side, surf + 1.45)
    _camdot = DIR[0]*(cam.location[0]-cx) + DIR[1]*(cam.location[1]-cy)
    assert _camdot > 0, 'camera must stay in front hemisphere' 
    look = Vector((cx, cy, surf + 1.02))
    cam.rotation_euler = (look - cam.location).to_track_quat('-Z', 'Y').to_euler()
    set_meshes_hidden(False)
    bpy.context.view_layer.update()
    return surf

if MODE == 'still':
    for ts in os.environ.get('T', '1.5,4.5,7.2,10.2,11.5').split(','):
        t = float(ts); t0 = time.time()
        surf = pose_all(t)
        for _r in KIR_ROOTS+ADRI_ROOTS:
            print('ROOTDBG',_r.name,_r.rotation_mode,[round(v,3) for v in _r.rotation_euler],
                  'Yaxis',[round(v,3) for v in _r.matrix_world.col[1][:3]],
                  'loc',[round(v,2) for v in _r.location],flush=True)
        print('CAMDBG',[round(v,2) for v in cam.location],'centre',[round(v,2) for v in center_at(t)],flush=True)
        print('STILL t', t, 'kir sole clear', round(body_min_z(KIR_BODY) - surf, 4),
              'adri sole clear', round(body_min_z(ADRI_BODY_MESH) - surf, 4), flush=True)
        sc.render.filepath = os.path.join(W, f'still-{t}.png')
        bpy.ops.render.render(write_still=True)
        print(f'STILL DONE {t} {time.time() - t0:.1f}s', flush=True)
elif MODE == 'bake':
    sc.frame_start, sc.frame_end = 1, NFRAMES
    MASK.rotation_mode = 'QUATERNION'
    for f in range(1, NFRAMES + 1):
        t = (f - 1) / FPS
        sc.frame_set(f)
        surf = pose_all(t)
        for arm in (KIR_ARM, BODY_ARM, HAIR_RIG):
            for pb in arm.pose.bones:
                pb.keyframe_insert('rotation_quaternion', frame=f)
                pb.keyframe_insert('location', frame=f)
        HAIR_RIG.rotation_mode='QUATERNION'
        HAIR_RIG.keyframe_insert('location', frame=f)
        HAIR_RIG.keyframe_insert('rotation_quaternion', frame=f)
        for o in KIR_ROOTS + ADRI_ROOTS + [cam] + [c[0] for c in CARS] + [w for c in CARS for w in c[1]] + [l[0] for l in LEAVES]:
            o.keyframe_insert('location', frame=f)
            o.keyframe_insert('rotation_euler', frame=f)
        MASK.keyframe_insert('location', frame=f)
        MASK.keyframe_insert('rotation_quaternion', frame=f)
        if f % 24 == 1:
            print('BAKE frame', f, 'kir sole', round(body_min_z(KIR_BODY) - surf, 4),
                  'adri sole', round(body_min_z(ADRI_BODY_MESH) - surf, 4), flush=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(W, 'baked.blend'))
    print('BAKE DONE saved baked.blend', flush=True)

else:
    frames_dir = os.path.join(W, 'frames'); os.makedirs(frames_dir, exist_ok=True)
    sc.render.image_settings.file_format = 'PNG'
    fa = int(os.environ.get('FRAME_A', '1')); fb = int(os.environ.get('FRAME_B', str(NFRAMES)))
    for f in range(fa, fb + 1):
        t = (f - 1) / FPS
        surf = pose_all(t)
        if f % 24 == 1:
            print('FRAME', f, 'kir sole', round(body_min_z(KIR_BODY) - surf, 4),
                  'adri sole', round(body_min_z(ADRI_BODY_MESH) - surf, 4), flush=True)
        sc.render.filepath = os.path.join(frames_dir, f'f_{f:04d}')
        bpy.ops.render.render(write_still=True)
    print('RENDER DONE', fa, fb, flush=True)
gait_report()
print('SCRIPT DONE', MODE)
