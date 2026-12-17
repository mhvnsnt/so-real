import bpy, json, math, sys
import numpy as np
from mathutils import Vector
W="/home/hatch/workspace/so-real-leonida/work/"
d=np.load(W+"leonida.npz"); lines=json.load(open(W+"lines.json"))
mode=sys.argv[sys.argv.index("--")+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'
sc.render.resolution_x=960; sc.render.resolution_y=540; sc.render.fps=24
sc.render.image_settings.file_format='PNG'; sc.render.filepath=W+"frames_"+mode+"/f_"
sc.frame_start=1
sc.display.shading.light='STUDIO'; sc.display.shading.color_type='MATERIAL'; sc.display.shading.show_cavity=True
world=bpy.data.worlds.new("W"); sc.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(0.35,0.65,0.9,1)
world.node_tree.nodes["Background"].inputs[1].default_value=0.7
sun=bpy.data.objects.new("sun",bpy.data.lights.new("sun",'SUN')); sc.collection.objects.link(sun)
sun.rotation_euler=(math.radians(50),0,math.radians(35)); sun.data.energy=3
def mat(name,col):
    m=bpy.data.materials.new(name); m.use_nodes=True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(*col,1)
    m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value=0.9
    return m
def mesh_obj(name,verts,faces,material):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); me.materials.append(material); return o
def boxes(name,mask,S,ox,oy,zex=1.0):
    bx,by,bw,bd,bh,bgz=[d[k][mask] for k in ("bx","by","bw","bd","bh","bgz")]
    verts=[]; faces=[]
    for x,y,w,dep,h,g in zip(bx,by,bw,bd,bh,bgz):
        x0,x1=(x-ox)*S,(x+w-ox)*S; y0,y1=(y-dep-oy)*S,(y-oy)*S; z0,z1=g*S,(g+h*zex)*S; i=len(verts)
        verts+=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
        faces+=[(i,i+1,i+2,i+3),(i+4,i+7,i+6,i+5),(i,i+4,i+5,i+1),(i+1,i+5,i+6,i+2),(i+2,i+6,i+7,i+3),(i+3,i+7,i+4,i)]
    return mesh_obj(name,verts,faces,mat(name,(0.85,0.8,0.75)))
def roads(name,S,ox,oy,box=None):
    verts=[];faces=[]; widths={0:14,1:10,2:8,3:5,4:4,5:3}
    for kind,ls in lines["roads"]:
        if kind>3: continue
        wdt=widths[kind]/2*S
        for pts in ls:
            for (x1,y1,z1),(x2,y2,z2) in zip(pts,pts[1:]):
                if box and not (box[0]<x1<box[2] and box[1]<y1<box[3]): continue
                dx,dy=(x2-x1)*S,(y2-y1)*S; L=math.hypot(dx,dy) or 1; px,py=-dy/L*wdt,dx/L*wdt; i=len(verts)
                verts+=[((x1-ox)*S+px,(y1-oy)*S+py,z1*S+0.02),((x1-ox)*S-px,(y1-oy)*S-py,z1*S+0.02),
                        ((x2-ox)*S-px,(y2-oy)*S-py,z2*S+0.02),((x2-ox)*S+px,(y2-oy)*S+py,z2*S+0.02)]
                faces.append((i,i+1,i+2,i+3))
    return mesh_obj(name,verts,faces,mat(name,(0.16,0.16,0.18)))
cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera=cam
def look(o,target):
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
if mode=="aerial":
    S=0.001; ox,oy=-3500,0
    terr=d["terr"]; h,w=terr.shape; x0,y0,step=float(d["x0"]),float(d["y0"]),float(d["step"])
    verts=[]; idx=np.full((h,w),-1,int)
    for r in range(h):
        for c in range(w):
            v=int(terr[r,c])
            if v==0: continue
            z=((v&0x7fff)/20-100); wet=bool(v&0x8000)
            idx[r,c]=len(verts); verts.append(((x0+c*step-ox)*S,(y0-r*step-oy)*S,( -1 if wet else max(z,0.5))*S*2))
    faces=[]
    for r in range(h-1):
        for c in range(w-1):
            q=[idx[r,c],idx[r,c+1],idx[r+1,c+1],idx[r+1,c]]
            if min(q)>=0: faces.append(tuple(q))
    mesh_obj("Leonida terrain (real heights)",verts,faces,mat("land",(0.25,0.55,0.3)))
    # water plane
    mesh_obj("water",[(-9,-9,-0.002),(9,-9,-0.002),(9,9,-0.002),(-9,9,-0.002)],[(0,1,2,3)],mat("water",(0.05,0.35,0.65)))
    boxes("Leonida buildings (real footprints+heights)",np.ones(len(d["bx"]),bool),S,ox,oy,zex=2.0)
    roads("Leonida roads (real graph)",S,ox,oy)
    sc.frame_end=36
    for f,pos,tgt in [(1,(2.5,-11,7),(0,0,0)),(36,(1.2,-4.5,2.6),(1.8,0.8,0))]:
        sc.frame_set(f); cam.location=pos; look(cam,tgt)
        cam.keyframe_insert("location",frame=f); cam.keyframe_insert("rotation_euler",frame=f)
else:
    cx,cy=-1042,-890; S=1.0
    mask=(np.abs(d["bx"]-cx)<420)&(np.abs(d["by"]-cy)<420)
    print("street buildings",int(mask.sum()))
    mesh_obj("ground",[(-450,-450,-0.05),(450,-450,-0.05),(450,450,-0.05),(-450,450,-0.05)],[(0,1,2,3)],mat("ground",(0.45,0.6,0.4)))
    boxes("Vice City buildings real footprint/height",mask,S,cx,cy)
    roads("Vice City roads",S,cx,cy,box=(cx-450,cy-450,cx+450,cy+450))
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath="/home/hatch/workspace/3d-show-casting/pond-bikini-topfix/work/pond-bikini-topfix-bob.glb")
    roots=[o for o in sc.objects if o not in before and o.parent is None]
    print("pond roots",[(o.name,o.type,o.dimensions[:]) for o in roots])
    sc.render.engine="BLENDER_EEVEE"; sc.eevee.taa_render_samples=4; sc.eevee.use_soft_shadows=False
    print("actions",[a.name for a in bpy.data.actions])
    for o in roots: o.location=(0,0,0); o.scale=(0.34,0.34,0.34)
    # idle sway on armature root
    arm=[o for o in roots if o.type=='ARMATURE']
    sc.frame_end=48
    for f in range(1,49,6):
        sc.frame_set(f)
        for o in roots:
            o.rotation_euler=(0,0,2.6+math.sin(f/48*math.pi*2)*0.35); o.location=(0,0,2.5+abs(math.sin(f/12*math.pi))*0.02)
            o.keyframe_insert("rotation_euler",frame=f); o.keyframe_insert("location",frame=f)
        ang=-0.6+f/48*1.2; cam.location=(math.sin(ang)*5.0,-math.cos(ang)*5.0,4.2); look(cam,(0,0,3.45))
        cam.keyframe_insert("location",frame=f); cam.keyframe_insert("rotation_euler",frame=f)
bpy.ops.wm.save_as_mainfile(filepath=W+"leonida_"+mode+".blend")
bpy.ops.render.render(animation=True)
print("DONE",mode)
