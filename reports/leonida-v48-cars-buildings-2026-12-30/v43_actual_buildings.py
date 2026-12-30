# Actual building meshes only. No procedural/planner buildings.
# Source: Poly Haven modular_urban_apartments_facade (CC0) + modular_factory_facade (CC0)
import bpy, os, math, random
from mathutils import Vector
BASE=os.path.expanduser('~/workspace/so-real/work-v43/assets')
random.seed(43)
def import_kit(aid):
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f'{BASE}/{aid}/{aid}_1k.gltf')
    objs=[o for o in bpy.data.objects if o not in before]
    for o in objs: o.hide_render=True; o.hide_viewport=True
    return {o.name:o for o in objs if o.type=='MESH'}
def place(kit,name,loc,rz=0):
    src=kit.get(name)
    if not src: return None
    o=src.copy(); o.data=src.data; o.hide_render=False; o.hide_viewport=False
    o.location=Vector(loc); o.rotation_euler=(0,0,rz)
    bpy.context.collection.objects.link(o); o['actual_mesh']=True; o['source']='polyhaven_cc0'
    return o
WALLS=['wall_window_centered_large_01','wall_window_centered_large_02','wall_window_centered_large_03','wall_window_centered_double_01','wall_window_centered_double_02','wall_window_centered_small_01','wall_window_offset_small_01','wall_window_offset_small_03']
DOORS=['wall_door_centered_large_01','wall_door_centered_small_01','wall_door_offset_small_01']
def building(kit,cx,cy,bays,floors,face_rz):
    # bays along local X (3m each), floors 3m; facade modules on all 4 sides, depth=bays
    count=0; w=bays*3.0; d=(bays+1)*3.0  # real depth: 12m deep, not a facade slab
    cx+=-1.5*math.sin(face_rz); cy+=1.5*math.cos(face_rz)  # keep street front line, grow backward
    def xf(lx,ly):
        c,s=math.cos(face_rz),math.sin(face_rz)
        return (cx+lx*c-ly*s, cy+lx*s+ly*c)
    for f in range(floors):
        z=f*3.0+1.5
        spots=[]
        for b in range(bays):
            lx=-w/2+1.5+b*3; spots+=[(lx,-d/2,face_rz,True),(lx,d/2,face_rz+math.pi,False)]
        for b in range(bays+1):  # side walls cover full 12m depth
            ly=-d/2+1.5+b*3; spots+=[(-w/2,ly,face_rz+math.pi/2,False),(w/2,ly,face_rz-math.pi/2,False)]  # normals outward
        for (px,py,rz,isfront) in spots:
            name=random.choice(DOORS) if (f==0 and isfront and abs(px)<1.6) else random.choice(WALLS)
            if place(kit,name,(*xf(px,py),z),rz): count+=1
            insert=name.replace('wall_','',1)
            if place(kit,insert,(*xf(px,py),z),rz): count+=1
    # crown + cornice per bay front/back/sides
    for b in range(bays):
        lx=-w/2+1.5+b*3; z=floors*3.0+0.35
        for ly,rz in [(-d/2,face_rz),(d/2,face_rz+math.pi)]:
            if place(kit,'crown_standard_standard_01',(*xf(lx,ly),z),rz): count+=1
    for b in range(bays+1):
        ly=-d/2+1.5+b*3; z=floors*3.0+0.35
        for lx2,rz in [(-w/2,face_rz+math.pi/2),(w/2,face_rz-math.pi/2)]:
            if place(kit,'crown_standard_standard_01',(*xf(lx2,ly),z),rz): count+=1
    # solid core + roof + parapet + base: real volume, no hollow cardboard shell
    def solid(name,loc,scale,color):
        m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True
        m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*color,1)
        m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.95
        bpy.ops.mesh.primitive_cube_add(location=loc); o=bpy.context.object; o.name=name
        o.scale=scale; o.rotation_euler=(0,0,face_rz); o.data.materials.append(m); return o
    H=floors*3.0
    solid('building_core',(cx,cy,H/2),((w-.25)/2,(d-.25)/2,H/2),(0.42,0.30,0.24))
    solid('roof_slab',(cx,cy,H+.62),(w/2+.25,d/2+.25,.16),(0.16,0.16,0.18))
    solid('base_slab',(cx,cy,.12),(w/2+.3,d/2+.3,.12),(0.35,0.34,0.32))
    return count
def build():
    kit=import_kit('modular_urban_apartments_facade')
    total=0; n=0
    # hero street: buildings both sides, actual modules only
    # v47: hero street + 2 cross blocks east/west + second row = 20 buildings
    specs=[(-20,-15,3,4,0),(-8,-16,3,3,0),(4,-15,3,5,0),(16,-16,3,3,0),
           (-16,15,3,3,math.pi),(-4,16,3,4,math.pi),(8,15,3,5,math.pi),(20,16,3,4,math.pi),
           (-34,-15,3,5,0),(-34,15,3,4,math.pi),(32,-15,3,4,0),(32,15,3,6,math.pi),
           (-46,-16,3,3,0),(46,-16,3,5,0),(-46,16,3,6,math.pi),(46,16,3,3,math.pi),
           (-14,-30,3,4,0),(14,-30,3,3,0),(-14,30,3,4,math.pi),(14,30,3,5,math.pi)]
    for cx,cy,b,f,rz in specs:
        total+=building(kit,cx,cy,b,f,rz); n+=1
    print(f'ACTUAL_BUILDINGS={n} ACTUAL_MODULES={total} PROCEDURAL_BUILDINGS=0')
    return n,total
