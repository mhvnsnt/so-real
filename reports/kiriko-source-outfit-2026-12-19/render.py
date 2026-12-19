import bpy, math, os
from mathutils import Vector
BASE='/home/hatch/workspace/3d-show-casting/kiriko-source-outfit'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=BASE+'/work/Kiriko-complete.glb')
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
for o in meshes:
    print('OBJ',o.name,len(o.data.vertices),[m.name if m else None for m in o.data.materials], 'keys', len(o.data.shape_keys.key_blocks)-1 if o.data.shape_keys else 0)
scene=bpy.context.scene
scene.render.engine='BLENDER_WORKBENCH'
scene.display.shading.light='STUDIO'; scene.display.shading.color_type='TEXTURE'
scene.display.shading.show_cavity=True; scene.display.shading.cavity_type='BOTH'
scene.display.shading.curvature_ridge_factor=1.2; scene.display.shading.curvature_valley_factor=1.0
scene.display.render_aa='FXAA'
scene.render.resolution_x=760; scene.render.resolution_y=950
scene.view_settings.view_transform='Standard'; scene.view_settings.look='None'; scene.view_settings.exposure=-0.15
world=bpy.data.worlds.new('W'); scene.world=world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(0.055,0.06,0.075,1)
world.node_tree.nodes['Background'].inputs[1].default_value=0.55
def light(name,loc,energy,size=2.0):
    d=bpy.data.lights.new(name,'AREA'); d.energy=energy; d.shape='DISK'; d.size=size
    o=bpy.data.objects.new(name,d); scene.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector((0,0,1.0))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light('Key',(2.2,-3.2,2.6),650,2.5); light('Fill',(-2.4,-2.6,1.6),260,2.5); light('Rim',(0,3.0,2.4),420,2.0)
cam=bpy.data.cameras.new('C'); cam.lens=52; cam.clip_start=0.01
co=bpy.data.objects.new('C',cam); scene.collection.objects.link(co); scene.camera=co
def bbox(names):
    pts=[]
    for o in meshes:
        if o.name in names:
            pts += [o.matrix_world@Vector(c) for c in o.bound_box]
    mn=Vector((min(p.x for p in pts),min(p.y for p in pts),min(p.z for p in pts)))
    mx=Vector((max(p.x for p in pts),max(p.y for p in pts),max(p.z for p in pts)))
    return mn,mx,(mn+mx)/2
def shot(name,visible,center,dist,az_deg,elev=0.06):
    for o in meshes: o.hide_render=o.name not in visible
    a=math.radians(az_deg)  # 0=front(-Y), 90=side(+X), 180=back
    loc=Vector(center)+Vector((dist*math.sin(a),-dist*math.cos(a),dist*elev))
    co.location=loc
    co.rotation_euler=(Vector(center)-loc).to_track_quat('-Z','Y').to_euler()
    scene.render.filepath=f'{BASE}/{name}.png'
    bpy.ops.render.render(write_still=True); print('SHOT',name,flush=True)
ALL=[o.name for o in meshes]
print('ALL',ALL)
mn,mx,c=bbox(ALL); print('BODY_BBOX',mn,mx)
for nm,az in [('kiriko-source-on-front',0),('kiriko-source-on-side',90),('kiriko-source-on-back',180),('kiriko-source-on-threequarter',38)]:
    shot(nm,ALL,(0,0,0.92),3.55,az,0.03)
# head close (mask on her)
for nm,az in [('kiriko-source-head-front',0),('kiriko-source-head-side',90)]:
    shot(nm,ALL,(0,0,1.66),0.95,az,0.02)
# isolated mask
mn,mx,c=bbox(['Mask']); print('MASK_BBOX',mn,mx,c)
for nm,az,el in [('mask-isolated-front',0,0.10),('mask-isolated-side',90,0.10),('mask-isolated-threequarter',42,0.28)]:
    shot(nm,['Mask'],tuple(c),0.62,az,el)
# isolated panty
mn,mx,c=bbox(['PS Panty Mesh']); print('PANTY_BBOX',mn,mx,c)
for nm,az,el in [('panty-isolated-front',0,0.10),('panty-isolated-back',180,0.10),('panty-isolated-threequarter',42,0.30)]:
    shot(nm,['PS Panty Mesh'],tuple(c),0.95,az,el)
print('DONE')
