import bpy
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/home/hatch/workspace/3d-show-casting/pond-bikini-fitfix/work/pond-bikini-fitfix.blend')
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.device='CPU'; sc.cycles.use_denoising=True
sc.display.shading.light='STUDIO'; sc.display.shading.color_type='MATERIAL'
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
def shot(name,loc,target,res=(560,900)):
    sc.render.resolution_x,sc.render.resolution_y=res
    co.location=loc; co.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=f'/home/hatch/workspace/3d-show-casting/pond-bikini-fitfix/{name}.png'
    bpy.ops.render.render(write_still=True); print('RENDERED',name)
shot('pond-fitfix-front',(0,-9.5,2.05),(0,0,2.05))
shot('pond-fitfix-side',(9.5,0,2.05),(0,0,2.05))
shot('pond-fitfix-back',(0,9.5,2.05),(0,0,2.05))
shot('pond-fitfix-pelvis-side',(3.2,-1.2,2.15),(0,0,2.12),(700,700))
shot('pond-fitfix-bust-front',(0,-3.4,2.95),(0,-0.2,2.9),(700,700))
