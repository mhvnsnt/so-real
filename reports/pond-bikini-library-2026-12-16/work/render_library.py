import bpy
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/home/hatch/workspace/3d-show-casting/pond-bikini-library/work/pond-bikini-library.blend')
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=True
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
colls={c.name:c for c in bpy.data.collections if c.name.startswith(('TOP','BOT'))}
def show(names):
    for n,c in colls.items(): c.hide_render=n not in names
def shot(name,loc=(0,-9.5,2.05)):
    sc.render.resolution_x,sc.render.resolution_y=420,660
    co.location=loc; co.rotation_euler=(Vector((0,0,2.05))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=f'/home/hatch/workspace/3d-show-casting/pond-bikini-library/pictures/{name}.png'
    bpy.ops.render.render(write_still=True); print('RENDERED',name,flush=True)
nums=[f'{i:02d}' for i in range(7,19)]
for n in nums:
    show({k for k in colls if k[3:5]==n}); shot(f'set{n}-front')
show({k for k in colls if k[3:5]=='09'}); shot('set09-side',(9.5,0,2.05)); shot('set09-back',(0,9.5,2.05))
for i,(t,b) in enumerate([('07','17'),('16','09'),('10','15'),('13','08')]):
    show({k for k in colls if k.startswith('TOP'+t) or k.startswith('BOT'+b)})
    shot(f'mix{i+1}-TOP{t}-BOT{b}')
# morph proof: dial body+garment keys identically
show({k for k in colls if k[3:5]=='07'})
for o in bpy.data.objects:
    if o.data and hasattr(o.data,'shape_keys') and o.data.shape_keys:
        for kb in o.data.shape_keys.key_blocks:
            if kb.name=='BellyInflate': kb.value=0.85; kb.mute=False
            if kb.name=='NipplesErect': kb.value=1.0; kb.mute=False
shot('morph-proof-set07-belly85')
for o in bpy.data.objects:
    if o.data and hasattr(o.data,'shape_keys') and o.data.shape_keys:
        for kb in o.data.shape_keys.key_blocks:
            if kb.name in ('BellyInflate','NipplesErect'): kb.value=0.0
# any-color proof: recolor set07 material 3 ways
mat=bpy.data.materials['lib-07-crisscross-wrap']
mix=[n for n in mat.node_tree.nodes if n.type=='MIX_RGB'][0]
for nm,c1,c2 in [('recolor-green',(0.02,0.42,0.07),(0.9,0.85,0.1)),('recolor-gold',(0.85,0.62,0.15),(0.35,0.03,0.1)),('recolor-sky',(0.35,0.65,0.9),(0.92,0.92,0.92))]:
    mix.inputs[1].default_value=(*c1,1); mix.inputs[2].default_value=(*c2,1); shot(nm)
print('DONE')
