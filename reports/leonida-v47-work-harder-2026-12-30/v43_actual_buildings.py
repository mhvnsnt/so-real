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
    count=0; w=bays*3.0; d=bays*3.0
    def xf(lx,ly):
        c,s=math.cos(face_rz),math.sin(face_rz)
        return (cx+lx*c-ly*s, cy+lx*s+ly*c)
    for f in range(floors):
        z=f*3.0+1.5
        for b in range(bays):
            lx=-w/2+1.5+b*3
            for (px,py,rz) in [(lx,-d/2,face_rz),(lx,d/2,face_rz+math.pi),(-w/2,lx,face_rz-math.pi/2),(w/2,lx,face_rz+math.pi/2)]:
                name=random.choice(DOORS) if (f==0 and b==bays//2 and rz==face_rz) else random.choice(WALLS)
                if place(kit,name,(*xf(px,py),z),rz): count+=1
                insert=name.replace('wall_','',1)  # window_*/door_* actual insert mesh
                if place(kit,insert,(*xf(px,py),z),rz): count+=1
    # crown + cornice per bay front/back/sides
    for b in range(bays):
        lx=-w/2+1.5+b*3; z=floors*3.0+0.35
        for ly,rz in [(-d/2,face_rz),(d/2,face_rz+math.pi)]:
            if place(kit,'crown_standard_standard_01',(*xf(lx,ly),z),rz): count+=1
        for lx2,rz in [(-w/2,face_rz-math.pi/2),(w/2,face_rz+math.pi/2)]:
            if place(kit,'crown_standard_standard_01',(*xf(lx2,lx),z),rz): count+=1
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
