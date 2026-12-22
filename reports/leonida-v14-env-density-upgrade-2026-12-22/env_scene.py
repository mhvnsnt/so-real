# So Real Leonida v14 environment density pass — standalone Blender scene.
# No external assets (v13 character/layout assets are not in repo; see REPORT).
# Procedural PBR-ish materials, visible traffic, palms, denser buildings.
import bpy, math, os, random, sys
random.seed(14)
OUT=os.environ.get('OUT',os.path.expanduser('~/workspace/so-real/work-v14/frames'))
os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
world=bpy.data.worlds.new("W"); sc.world=world; world.use_nodes=True
bg=world.node_tree.nodes["Background"]; bg.inputs[0].default_value=(0.55,0.75,0.95,1); bg.inputs[1].default_value=0.62
sun=bpy.data.objects.new("sun",bpy.data.lights.new("sun",'SUN')); sc.collection.objects.link(sun)
sun.rotation_euler=(math.radians(42),0,math.radians(35)); sun.data.energy=4.1
def mat(name,col,rough=0.85,noise=0.0,scale=8.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    b=nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=rough
    if noise:
        tex=nt.nodes.new("ShaderNodeTexNoise"); tex.inputs["Scale"].default_value=scale; tex.inputs["Detail"].default_value=6
        ramp=nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].color=(*(c*(1-noise) for c in col),1)
        ramp.color_ramp.elements[1].color=(*(min(1,c*(1+noise)) for c in col),1)
        tc=nt.nodes.new("ShaderNodeTexCoord"); mp=nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value=(1,1,1)
        nt.links.new(tc.outputs["Object"],mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"],tex.inputs["Vector"])
        nt.links.new(tex.outputs["Fac"],ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"],b.inputs["Base Color"])
        bump=nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value=0.4; bump.inputs["Distance"].default_value=0.03
        nt.links.new(tex.outputs["Fac"],bump.inputs["Height"]); nt.links.new(bump.outputs["Normal"],b.inputs["Normal"])
    else: b.inputs["Base Color"].default_value=(*col,1)
    return m
ASPH=mat("asphalt",(0.16,0.16,0.17),0.95,0.5,25); CONC=mat("concrete",(0.62,0.60,0.56),0.95,0.35,18)
GRASS=mat("grass",(0.22,0.45,0.18),1.0,0.6,30); SAND=mat("sand",(0.76,0.68,0.5),1.0,0.3,20)
WHITE=mat("paint",(0.95,0.95,0.92),0.7); YEL=mat("yellow",(0.95,0.75,0.15),0.7)
GLASS=mat("glass",(0.25,0.45,0.6),0.15); DARK=mat("dark",(0.08,0.08,0.09),0.6)
def box(name,loc,scale,material,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if material: o.data.materials.append(material)
    return o
def cyl(name,loc,radius,depth,material,rot=(0,0,0),verts=12):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=radius,depth=depth,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name
    if material: o.data.materials.append(material)
    return o
# ground layers: grass base, road along Y, sidewalks, curbs, lane paint
box("grass",(0,0,-0.06),(160,220,0.1),GRASS)
box("road",(0,0,0.0),(14,220,0.08),ASPH)
for sx in (-8.5,8.5): box("sidewalk",(sx,0,0.09),(3,220,0.18),CONC)
for sx in (-7.1,7.1): box("curb",(sx,0,0.13),(0.25,220,0.26),CONC)
for i in range(-50,51,4): box("lane_dash",(0,i,0.06),(0.18,2.0,0.02),YEL)
for sx in (-3.5,3.5):
    for i in range(-50,51,4): box("lane_white",(sx,i,0.06),(0.14,2.0,0.02),WHITE)
# crosswalk foreground
for i in range(-3,4): box("crosswalk",(i*1.8,-14,0.06),(1.0,3.2,0.02),WHITE)
# buildings both sides, denser + storefronts + windows + roofs
palette=[(0.92,0.72,0.58),(0.95,0.62,0.58),(0.55,0.78,0.88),(0.96,0.8,0.45),(0.65,0.88,0.68),(0.9,0.7,0.9),(0.94,0.9,0.84)]
nb=0
for side in (-1,1):
    y=-70
    while y<95:
        w=random.uniform(10,18); d=random.uniform(9,15); h=random.uniform(8,34)
        x=side*(13+d/2+random.uniform(0,4))
        m=mat(f"bld{nb}",random.choice(palette),0.85)
        box(f"building{nb}",(x,y+w/2,h/2),(d,w,h),m)
        box(f"roof{nb}",(x,y+w/2,h+0.25),(d+0.4,w+0.4,0.5),mat(f"roofm{nb}",(0.35,0.3,0.28),0.95))
        # storefront glass facing road
        box(f"store{nb}",(side*12.8,y+w/2,1.6),(0.3,w*0.8,3.2),GLASS)
        # window grid facing road (instanced thin boxes, capped)
        rows=int(h//3); cols=int(w//2.2)
        for r in range(1,rows if abs(y)<45 else 1):
            for c in range(cols):
                if random.random()<0.25: continue
                box(f"win{nb}",(side*(13-0.05),y+1.2+c*2.2,2.5+r*3),(0.12,1.3,1.7),GLASS)
        nb+=1; y+=w+random.uniform(1.5,5)
print("BUILDINGS",nb)
# palms (procedural, low-poly — fixes v13 OOM tree defect)
trunk=mat("trunk",(0.4,0.3,0.2),0.95,0.4,12); frond=mat("frond",(0.15,0.5,0.2),0.9,0.4,10)
npalm=0
for side in (-1,1):
    for y in range(-60,91,9):
        x=side*9.8+random.uniform(-0.4,0.4); h=random.uniform(5.5,8)
        cyl("palm_trunk",(x,y,h/2),0.14,h,trunk,rot=(math.radians(random.uniform(-4,4)),0,0),verts=8)
        for k in range(9):
            a=k/9*math.tau
            box("frond",(x+math.cos(a)*1.5,y+math.sin(a)*1.5,h+0.25),(3.0,0.28,0.06),frond,rot=(0,math.radians(-22),a))
        npalm+=1
print("PALMS",npalm)
# lamps, barriers, benches, planters, hydrant-ish props
lampm=mat("lamp",(0.2,0.2,0.22),0.5)
for side in (-1,1):
    for y in range(-55,86,14):
        cyl("lamp_pole",(side*7.6,y,2.6),0.07,5.2,lampm,verts=8)
        box("lamp_arm",(side*7.0,y,5.2),(1.4,0.1,0.1),lampm)
        box("lamp_head",(side*6.4,y,5.15),(0.5,0.25,0.12),WHITE)
    for y in range(-40,71,18):
        box("bench",(side*9.2,y,0.45),(0.6,2.2,0.12),mat("wood",(0.5,0.35,0.2),0.9,0.3,10))
        box("planter",(side*9.4,y+3,0.35),(0.9,0.9,0.7),CONC)
        cyl("shrub",(side*9.4,y+3,0.95),0.5,0.7,frond,verts=10)
for y in (44,):
    for x in (-5,-2.5,0,2.5,5): box("barrier",(x,y,0.5),(2.2,0.4,1.0),CONC)
# parked covered cars + uncovered parked cars
def car(name,x,y,yaw,col,covered=False):
    g=[]
    body=mat(name+"_paint",col,0.35 if not covered else 0.95,0.15 if covered else 0.0,8)
    g.append(box(name+"_body",(x,y,0.55),(1.8,4.4,0.75),body,rot=(0,0,yaw)))
    g.append(box(name+"_cab",(x,y-0.2,1.12),(1.6,2.2,0.6),GLASS if not covered else body,rot=(0,0,yaw)))
    for dx,dy in ((-0.8,1.45),(0.8,1.45),(-0.8,-1.45),(0.8,-1.45)):
        wx=x+dx*math.cos(yaw)-dy*math.sin(yaw); wy=y+dx*math.sin(yaw)+dy*math.cos(yaw)
        g.append(cyl(name+"_wheel",(wx,wy,0.34),0.34,0.24,DARK,rot=(0,math.radians(90),yaw),verts=16))
    return g
car("covered1",5.6,-6,0,(0.55,0.53,0.5),True); car("covered2",-5.6,10,0,(0.5,0.5,0.52),True)
car("parked_red",5.6,14,0,(0.75,0.12,0.1)); car("parked_blue",-5.6,-18,0,(0.1,0.25,0.7))
car("parked_teal",5.6,34,0,(0.05,0.55,0.55)); car("parked_white",-5.6,38,0,(0.92,0.92,0.9))
# moving traffic IN FRAME (v13 defect fix): lane x=-1.75 heading +Y, x=+1.75 heading -Y
traffic=[]
traffic.append((car("traffic_red",-1.75,-26,0,(0.8,0.15,0.12)),-1.75,-26,1))
traffic.append((car("traffic_yellow",1.75,30,math.pi,(0.95,0.75,0.1)),1.75,30,-1))
traffic.append((car("traffic_green",-1.75,18,0,(0.1,0.6,0.3)),-1.75,18,1))
# camera front, street view
cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera=cam
cam.location=(0,-26,3.4); cam.rotation_euler=(math.radians(84),0,0); cam.data.lens=32
sc.render.engine=os.environ.get('ENGINE','BLENDER_WORKBENCH')
sc.display.shading.light='STUDIO'; sc.display.shading.color_type='MATERIAL'; sc.display.shading.show_cavity=True; sc.display.shading.cavity_type='BOTH'
if sc.render.engine=='CYCLES': sc.cycles.samples=int(os.environ.get('SAMPLES','8')); sc.cycles.use_denoising=os.environ.get('DENOISE','1')=='1'; sc.cycles.device='CPU'; sc.cycles.max_bounces=2
sc.render.resolution_x=1280; sc.render.resolution_y=720; sc.render.resolution_percentage=100
sc.render.fps=12; sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=-0.1
sc.render.image_settings.file_format='PNG'
N=int(os.environ.get('NFRAMES','60'))
for f in range(int(os.environ.get('START','1')),N+1):
    t=(f-1)/12.0
    for objs,x,y0,dirn in traffic:
        dy=dirn*t*7.0  # 7 m/s
        bob=0.03*math.sin(t*9+x)
        for o in objs:
            if not hasattr(o,'_y0'): o['_y0']=o.location.y; o['_z0']=o.location.z
            o.location.y=o['_y0']+dy; o.location.z=o['_z0']+bob
    cam.location=(0.6*math.sin(t*0.5),-26+ t*1.1,3.4+0.15*math.sin(t*0.8))
    sc.frame_set(f)
    sc.render.filepath=os.path.join(OUT,f"f_{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    print("FRAME",f,flush=True)
print("DONE",N,"buildings",nb,"palms",npalm,"objects",len(bpy.data.objects))

import os as _os; _os._exit(0)
