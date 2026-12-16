import bpy
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/home/hatch/workspace/3d-show-casting/pond-bikini-options/work/pond-bikini-options.blend')
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=10; sc.cycles.device='CPU'; sc.cycles.use_denoising=True
w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True
w.node_tree.nodes['Background'].inputs[0].default_value=(0.16,0.17,0.20,1)
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,-0.19))
f=bpy.context.object; m=bpy.data.materials.new('floor'); m.diffuse_color=(0.28,0.29,0.33,1); f.data.materials.append(m)
for loc,e in [((3,-4,6),3),((-3,-2,4),1.5),((0,4,5),1.5)]:
    ld=bpy.data.lights.new('L','SUN'); ld.energy=e
    lo=bpy.data.objects.new('L',ld); sc.collection.objects.link(lo); lo.location=loc
    lo.rotation_euler=(Vector((0,0,2.1))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
cam=bpy.data.cameras.new('C'); cam.lens=50
co=bpy.data.objects.new('C',cam); sc.collection.objects.link(co); sc.camera=co
def shot(name,loc):
    sc.render.resolution_x,sc.render.resolution_y=480,760
    co.location=loc; co.rotation_euler=(Vector((0,0,2.05))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=f'/home/hatch/workspace/3d-show-casting/pond-bikini-options/pictures/{name}.png'
    bpy.ops.render.render(write_still=True); print('RENDERED',name)
colls=[c for c in bpy.data.collections if c.name[0].isdigit()]
for c in sorted(colls,key=lambda c:c.name):
    for o in colls: o.hide_render=True
    c.hide_render=False
    shot(c.name+'-front',(0,-9.5,2.05))
    if c.name.startswith('1') or c.name.startswith('4'):
        shot(c.name+'-side',(9.5,0,2.05)); shot(c.name+'-back',(0,9.5,2.05))
print('DONE')
