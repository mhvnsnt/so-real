import bpy, os, math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
p=os.path.expanduser('~/workspace/megami-hair-audit-dec24/work/megami-nomorph.glb')
bpy.ops.import_scene.gltf(filepath=p)
objs=list(bpy.data.objects)
def mats(o): return ' '.join(m.name for m in o.data.materials if m) if o.type=='MESH' else ''
for o in objs:
    if o.type=='MESH': print('MESH',o.name,len(o.data.vertices),mats(o)[:80],flush=True)
# cap textures 768 (above v20 girl768), strip shape keys
for img in bpy.data.images:
    if max(img.size)>768: img.scale(768,768)
for o in objs:
    if o.type=='MESH' and o.data.shape_keys: o.data.shape_key_clear()
# render-only decimate huge afro/strand for RAM (named LOD, source untouched)
for o in objs:
    if o.type=='MESH' and len(o.data.vertices)>100000:
        for md in [m for m in o.modifiers if m.type=='ARMATURE']: md.show_viewport=False
        d=o.modifiers.new('lod','DECIMATE'); d.ratio=0.45
        bpy.context.view_layer.objects.active=o
        try: bpy.ops.object.modifier_apply(modifier=d.name); print('LOD',o.name,len(o.data.vertices),flush=True)
        except Exception as e: print('LOD fail',o.name,e)
        for md in [m for m in o.modifiers if m.type=='ARMATURE']: md.show_viewport=True
# identify layers
layers={}
for o in objs:
    if o.type!='MESH': continue
    m=mats(o); v=len(o.data.vertices)
    if 'AngelAfro' in m: layers['afro']=o
    elif '25_Material40' in m: layers['parvati_clumps']=o
    elif 'lash_dark' in m: layers['lashes']=o
    elif 'headgear' in m: layers['goggles']=o
    elif 'AngelHeadband' in m: layers['headband']=o
    elif 'AngelHairBlack' in m and v<600: layers['scalp_cap']=o
    elif 'AngelHair' in m: layers['straight']=o
    elif 'Torso-6' in m: layers['strand_full']=o
print('LAYERS',{k:(o.name,len(o.data.vertices)) for k,o in layers.items()},flush=True)
# world, lights, camera front head/torso (glTF import: +Y up becomes Z up, front -Y?)
sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.samples=4; sc.cycles.use_denoising=True
sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.max_bounces=4
sc.cycles.adaptive_threshold=0.08; sc.cycles.device='CPU'
sc.render.resolution_x=1280; sc.render.resolution_y=720; sc.render.resolution_percentage=100
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True
w.node_tree.nodes['Background'].inputs[0].default_value=(0.55,0.65,0.8,1)
w.node_tree.nodes['Background'].inputs[1].default_value=0.7
def light(name,typ,loc,energy,rot=(0,0,0)):
    ld=bpy.data.lights.new(name,typ); ld.energy=energy
    if typ=='SUN': ld.angle=0.08
    o=bpy.data.objects.new(name,ld); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
light('sun','SUN',(2,-3,4),3.0,(math.radians(50),0,math.radians(25)))
light('fill','AREA',(0,-2.2,1.7),250,(math.radians(90),0,0))
cam=bpy.data.cameras.new('cam'); cam.lens=55
co=bpy.data.objects.new('cam',cam); sc.collection.objects.link(co); sc.camera=co
# determine front: goggles centre y sign in blender coords
bpy.context.view_layer.update()
g=layers.get('goggles')
print('goggles world',tuple(g.matrix_world.translation) if g else None,flush=True)
front=-1.0  # eye-checked: +Y is her back
co.location=(0.25,front*1.55,1.62)
target=Vector((0,0,1.52)); d=target-Vector(co.location)
co.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
out=os.path.expanduser('~/workspace/megami-hair-audit-dec24')
# BEFORE all layers
sc.render.filepath=os.path.join(out,'megami-before-all-hair-layers.png')
bpy.ops.render.render(write_still=True)
# AFTER afro only: hide clumps/straight/headband/goggles/lashes (switchable options kept in source)
for k in ('parvati_clumps','straight','headband','goggles','lashes'):
    if k in layers: layers[k].hide_render=True; print('HIDE',k,flush=True)
# afro material sheen pass (scene only): flat 0.01/rough0.9 -> warm near-black + sheen
for m in bpy.data.materials:
    if 'AngelAfro' in m.name and m.use_nodes:
        bsdf=m.node_tree.nodes.get('Principled BSDF')
        if bsdf:
            bsdf.inputs['Base Color'].default_value=(0.015,0.012,0.01,1)
            bsdf.inputs['Roughness'].default_value=0.8
            for inp,val in (('Sheen Weight',0.0),('Sheen Roughness',0.45)):
                if inp in bsdf.inputs: bsdf.inputs[inp].default_value=val
            if 'Sheen Color' in bsdf.inputs: bsdf.inputs['Sheen Color'].default_value=(0.35,0.25,0.18,1)
sc.render.filepath=os.path.join(out,'megami-after-afro-only-cleaned.png')
bpy.ops.render.render(write_still=True)

af=layers['afro']; print('AFRO loc before',tuple(af.location),flush=True)
af.location.z-=0.10; af.location.y-=0.015
sc.render.filepath=os.path.join(out,'megami-after-afro-reseated.png')
bpy.ops.render.render(write_still=True)
if 'parvati_clumps' in layers: layers['parvati_clumps'].hide_render=False
sc.render.filepath=os.path.join(out,'megami-after-afro-reseated-clumps.png')
bpy.ops.render.render(write_still=True)
print('DONE',flush=True)
