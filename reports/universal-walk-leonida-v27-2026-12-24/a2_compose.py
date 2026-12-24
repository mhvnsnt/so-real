import bpy, os, math
from mathutils import Vector
# A2 Roses & Bows compose (owner pick 2026-11-08): pantie3+garter+stockings
# (bra removed), Sugar choker, Flora hair, black gauntlets, tiger eyes.
# Parts from western-heart customization/parts/megami-default, placement 0
# per customization/profiles/megami.json. A1 outfit + stacked hair hidden
# as kept options, source GLBs untouched. - Muse Fringe
bpy.ops.wm.read_factory_settings(use_empty=True)
base = os.path.expanduser('~/workspace/universal-walk-leonida-v27')
bpy.ops.import_scene.gltf(filepath=os.path.join(base, 'work/megami-nomorph.glb'))
objs = list(bpy.data.objects)
def mats(o): return ' '.join(m.name for m in o.data.materials if m) if o.type == 'MESH' else ''
arm = [o for o in objs if o.type == 'ARMATURE'][0]
print('BASE arm', arm.name, len(arm.data.bones), flush=True)
for o in objs:
    if o.type != 'MESH': continue
    m = mats(o)
    hide = any(k in m for k in ('AngelAfro','25_Material40','lash_dark','headgear',
        'AngelHeadband','AngelHair','24_Material43','24_Material45','24_Material42',
        '24_Material44'))  # all hair systems + A1 top/bottom/shoes/gauntlets
    if hide:
        o.hide_render = True; o.hide_viewport = True
        print('HIDE A1/hair', o.name, m[:50], flush=True)
for img in bpy.data.images:
    if max(img.size) > 768: img.scale(768, 768)
for o in list(bpy.data.objects):
    if o.type == 'MESH' and o.data.shape_keys: o.data.shape_key_clear()
# decimate body strand only for RAM (named LOD, render only)
for o in list(bpy.data.objects):
    if o.type == 'MESH' and not o.hide_render and len(o.data.vertices) > 100000:
        for md in [m for m in o.modifiers if m.type == 'ARMATURE']: md.show_viewport = False
        d = o.modifiers.new('lod', 'DECIMATE'); d.ratio = 0.45
        bpy.context.view_layer.objects.active = o
        try: bpy.ops.object.modifier_apply(modifier=d.name); print('LOD', o.name, len(o.data.vertices), flush=True)
        except Exception as e: print('LOD fail', o.name, e)
        for md in [m for m in o.modifiers if m.type == 'ARMATURE']: md.show_viewport = True

parts = ['roses-bows-pantie.glb','roses-bows-garter-belt.glb','roses-bows-stockings.glb',
         'sugar-choker.glb','gauntlets-black.glb','flora-hair.glb']
for pf in parts:
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(base, 'a2-parts', pf))
    new = [o for o in bpy.data.objects if o not in before]
    for o in new:
        if o.type == 'MESH':
            print('PART', pf, o.name, len(o.data.vertices), mats(o)[:60], flush=True)
            if o.data.shape_keys: o.data.shape_key_clear()
            # fit older-base parts to taller combine body (measured v1/v2
            # eye-check: gauntlets floated out/up, stockings/garter wide)
            _fit={'gauntlets-black.glb':(0.80,-0.08),'roses-bows-stockings.glb':(0.85,0.0),
                  'roses-bows-garter-belt.glb':(0.92,0.0)}.get(pf)
            if _fit and len(o.data.vertices)>1000:
                o.scale.x*=_fit[0]; o.location.z+=_fit[1]
                print('FIT',pf,_fit,flush=True)
    if pf == 'flora-hair.glb':
        for o in new:
            if o.type == 'MESH' and len(o.data.vertices) > 1000:
                bpy.context.view_layer.update()
                bb=[o.matrix_world @ Vector(c) for c in o.bound_box]
                print('FLORA bbox z',round(min(v.z for v in bb),3),round(max(v.z for v in bb),3),flush=True)
                o.location.z -= float(os.environ.get('FLORA_DZ','0.12'))
                o.location.y -= float(os.environ.get('FLORA_DY','0.0'))
                bpy.context.view_layer.update()
                bb=[o.matrix_world @ Vector(c) for c in o.bound_box]
                print('FLORA seated z',round(min(v.z for v in bb),3),round(max(v.z for v in bb),3),flush=True)
    for img in bpy.data.images:
        if max(img.size) > 768: img.scale(768, 768)
    bpy.context.view_layer.update()

sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.samples = 4; sc.cycles.use_denoising = True
sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.cycles.max_bounces = 4
sc.cycles.adaptive_threshold = 0.08; sc.cycles.device = 'CPU'
sc.render.resolution_x = 1280; sc.render.resolution_y = 720; sc.render.resolution_percentage = 100
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.55, 0.65, 0.8, 1)
w.node_tree.nodes['Background'].inputs[1].default_value = 0.7
def light(name, typ, loc, energy, rot=(0,0,0)):
    ld = bpy.data.lights.new(name, typ); ld.energy = energy
    if typ == 'SUN': ld.angle = 0.08
    o = bpy.data.objects.new(name, ld); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; return o
light('sun', 'SUN', (2, -3, 4), 3.0, (math.radians(50), 0, math.radians(25)))
light('fill', 'AREA', (0, -2.2, 1.7), 250, (math.radians(90), 0, 0))
cam = bpy.data.cameras.new('cam'); cam.lens = 50
co = bpy.data.objects.new('cam', cam); sc.collection.objects.link(co); sc.camera = co
def shot(name, loc, target):
    co.location = loc
    d = Vector(target) - Vector(loc)
    co.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(base, name)
    bpy.ops.render.render(write_still=True)
    print('SHOT', name, flush=True)
# front = -Y (audit eye-checked)
shot('megami-a2-roses-bows-front.png', (0.3, -3.4, 1.05), (0, 0, 0.95))
shot('megami-a2-roses-bows-side.png', (3.4, -0.4, 1.05), (0, 0, 0.95))
shot('megami-a2-roses-bows-back.png', (-0.3, 3.4, 1.05), (0, 0, 0.95))
shot('megami-a2-roses-bows-closeup.png', (0.25, -1.55, 1.62), (0, 0, 1.52))
print('DONE A2', flush=True)
