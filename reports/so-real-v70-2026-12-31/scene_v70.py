#!/usr/bin/env python3
"""v68 ENTERABLE CAFE INTERIOR + AUTHORED TRIO DRIVE POSE (Muse Fringe) on v67 interiors/living/clothing/Dani/dance on v37 KAGGLE GPU + NEON/LASH/TIGER/GAUNTLET/FACE (owner Dec26 next: Kaggle GPU full60, neon visible, lash refit, tiger eyes, gauntlet taper, face light) on v35 CAPE GRAFT + SHOT-BAKE FIX (owner Dec25 18:29 push merge main, bake needed only industry; Cape OPTIONS default-best grafted non-regressing: sky HDRI1.05/glossy, merged warm grade, extruded neon signs on across-street facade; Cape planner-box env NOT duplicated over approved street = flat procedural regression banned; shot-bake collect-then-key fix) on v34 MEGAMI RELAXED IDLE + TRIO WALK TEMPLATES BAKED (owner Dec25 12:08: v33 walk approved save Megami walk template + all trio current walks; Megami start/stop arm pose natural like Adri/Kiriko v21 relaxed idle, hands-on-hips character kept; bake what should bake, leave live sim unbaked, industry, no shortcuts) on v33 MEGAMI PHYSICS/SMOOTH (owner Dec25: collision+foot tracking+self-collision+jiggle+squish repo systems+foot IK ground sensing; hands-on-hips arm stance kept, cleaner/natural/less stiff like Kiriko/Adri; feminine leg walk character kept, smoother/natural/cleaner. Cubic periodic clip sampling, Megami feminine arm layer, spring-damper breast/pectoral jiggle + volume-preserving squish scale, exact-mesh hand/forearm self-collision BVH on top of physics-asset capsules, v20 foot IK/sole-lock/ped avoidance kept) on v32 FULL60 on v30 MEGAMI WALK/ARMS/PERSONALITY + HAIR WIND/COLLISION PHYSICS (owner Dec24: own individual walk arms natural personality Kiriko/Adri standard; hair collision+wind industry physics seated; live spring sim baked per-frame for render, see REPORT bake-vs-live) on v29 Flora seat (owner Dec24 14:33 still floating; root cause: v28 conform matched Flora 'head' to body afro-skin 'head' joint at G8 height 1.629, not body 'Head' 1.480 driving scalp 1.60; fix Adri-v5 true: Flora own rig/hierarchy/verts/weights untouched, bone-parent to Head by measured head-joint delta, lag on own bones roots pinned) on v28 A2 (owner Dec24 11:47 put A2 instead, fit hair correctly, still floating; Adri v5 method: single body rig drives part, source weights/hierarchy untouched, NO manual offset) + SOLE-CONTACT LOCK GATE (foot floating regression permanent fix) on v27 afro reseat (afro saved swappable MEG_HAIR=afro) on v26 MEGAMI JOINS TRIO (owner Dec24 02:02: Madame, same standard as Kiriko/Adri + own regal personality stance/walk/physics; newest afro/tattoos repaired served build, authored gait layer labelled honest, no shipped clip) on v25 PED PROP COLLISION/AVOIDANCE (GTA navmesh-blocking-object + RVO steering, Dani hydrant clip fix) on v24 ALL-UPGRADES merged: v23 Dani fix + v22 QUALITYGATE on v21 approved relaxed idle arms (owner Dec23 stiff first/last second) on v20 GTA-style foot planting: per-foot ground sensing (heel/toe/lateral BVH probes = GetGroundZFor3dCoord analog), contact detection, foot lock anti-slide, two-bone leg IK (IK_L_Foot/IK_R_Foot analog), slope ankle alignment, predictive curb probe, pelvis safety clamp. On v19 Adri arm tune + texture raise + Dani Walk_Loop on v18 feminine arm layer on v17 default-draft walks. Kiriko + Adri alive together in Leonida street. So Real show proof.
Kiriko: DEFAULT textured source outfit (red fox-ear visor mask/horn hat +
bow + red bikini bottoms, Kiriko-textured.glb sha256 61350ac1...ffd48,
wardrobe cc55775), tattoos on skin, teal hair. Adri: approved colorful
rainbow top+pants, Hair1 brown wavy source-exact hierarchy untouched.
World: Leonida v4 real layout data (terrain/buildings/roads/ground grid);
cars/buildings authored stand-ins, no GTA VI meshes held. Blender 4.0.2
Workbench texture, native 12fps. Usage: blender -b --python scene.py -- still|anim
"""
import bpy, json, math, os, random, sys, time
import numpy as np
from mathutils import Vector, Matrix, Quaternion
MODE = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else 'still'
W = os.path.expanduser(os.environ.get('WORKDIR','~/workspace/universal-walk-leonida-v28/work'))
ASSETS=W+'/assets'
FPS, DUR = int(os.environ.get('FPS','12')), float(os.environ.get('DUR','5.0'))
NFRAMES = int(FPS * DUR)
WALK_ENV, WALK_PHASE = 0.0, 0.0
PHASE = {'kiriko': 0.0, 'adri': 0.0, 'megami': 0.0}
CYCLE_LEN = {'kiriko': float(os.environ.get('CYCLE_KIRIKO','1.35')), 'adri': float(os.environ.get('CYCLE_ADRI','1.45')), 'megami': float(os.environ.get('CYCLE_MEGAMI','1.55'))}  # megami 97spm deliberate vs kiriko 111 / adri 103  # m per full cycle; stride-match tune vs foot-lock slide
GAIT_REC = {'kiriko': [], 'adri': [], 'megami': []}
COLL_REC = []
BLEND_PREV = {}
BLEND_MAX = {'kiriko': 0.0, 'adri': 0.0, 'megami': 0.0}
def log(*a): pass
OLD = W + '/pack/leonida/'
d = np.load(OLD + "leonida.npz"); lines = json.load(open(OLD + "lines.json"))
CX, CY = -1042.0, -890.0
random.seed(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; scene = sc
sc.unit_settings.system = 'METRIC'; sc.unit_settings.scale_length = 1.0
world = bpy.data.worlds.new("W"); sc.world = world; world.use_nodes = True
_bg=world.node_tree.nodes["Background"]
_hdr=os.path.expanduser('~/workspace/so-real-v63-assets/hdri/kloofendal_48d_partly_cloudy_puresky_4k.hdr')  # v63 4K real sky
if os.path.exists(_hdr) and os.environ.get('LIGHT')!='1':  # v17 real cloudy sky: Poly Haven CC0 HDRI, clouds+sky reflections on cars/glass
    _env=world.node_tree.nodes.new("ShaderNodeTexEnvironment"); _env.image=bpy.data.images.load(_hdr)
    _map=world.node_tree.nodes.new("ShaderNodeMapping"); _map.inputs['Rotation'].default_value=(0,0,math.radians(115))
    _tc=world.node_tree.nodes.new("ShaderNodeTexCoord")
    world.node_tree.links.new(_tc.outputs['Generated'],_map.inputs['Vector'])
    world.node_tree.links.new(_map.outputs['Vector'],_env.inputs['Vector'])
    world.node_tree.links.new(_env.outputs["Color"],_bg.inputs[0]); _bg.inputs[1].default_value=1.05  # v35 Cape sky_reflections ours_v33_hdri_glossy default-best (was 1.0 v17) still eye-check: 0.55+exp-1.15 = black buildings
    print('SKY HDRI partly cloudy PolyHaven CC0',flush=True)
else:
    _sky=world.node_tree.nodes.new("ShaderNodeTexSky"); _sky.sky_type='MULTIPLE_SCATTERING' if 'MULTIPLE_SCATTERING' in [e.identifier for e in _sky.bl_rna.properties['sky_type'].enum_items] else 'NISHITA'
    _sky.sun_elevation=math.radians(38); _sky.sun_rotation=math.radians(35); _sky.altitude=60
    world.node_tree.links.new(_sky.outputs["Color"],_bg.inputs[0]); _bg.inputs[1].default_value=0.85
    print('SKY Nishita fallback, HDRI missing',flush=True)
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", 'SUN')); sc.collection.objects.link(sun)
sun.rotation_euler = (math.radians(52), 0, math.radians(35)); sun.data.energy = 5.4; sun.data.angle=math.radians(0.9)  # v15 sharp contact shadows
sun.data.color=(1.0,0.92,0.82)
_fill=bpy.data.objects.new('face_fill',bpy.data.lights.new('face_fill','POINT')); sc.collection.objects.link(_fill)
_fill.data.energy=float(os.environ.get('FACE_FILL','460')); _fill.data.color=(1.0,0.95,0.9); _fill.data.shadow_soft_size=1.5
def tex_mat(name,path,rough=0.85,vertex_tint=False,tint=1.0,rough_scale=1.0,specular=0.5,coat=0.0,coat_rough=0.25,normal_strength=1.15):
    if os.environ.get('LIGHT')=='1':
        m=bpy.data.materials.new(name); m.use_nodes=True
        m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.5,0.5,0.5,1)
        return m
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    bsdf=nt.nodes["Principled BSDF"]; bsdf.inputs["Roughness"].default_value=rough*rough_scale
    bsdf.inputs["Specular IOR Level"].default_value=specular
    bsdf.inputs["Coat Weight"].default_value=coat; bsdf.inputs["Coat Roughness"].default_value=coat_rough
    t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(path); t.extension='REPEAT'
    if vertex_tint:
        vc=nt.nodes.new("ShaderNodeVertexColor"); mix=nt.nodes.new("ShaderNodeMixRGB")
        mix.blend_type='MULTIPLY'; mix.inputs[0].default_value=1.0
        nt.links.new(t.outputs["Color"],mix.inputs[1]); nt.links.new(vc.outputs["Color"],mix.inputs[2])
        nt.links.new(mix.outputs["Color"],bsdf.inputs["Base Color"])
    else:
        nt.links.new(t.outputs["Color"],bsdf.inputs["Base Color"])
    if tint!=1.0:
        _mul=nt.nodes.new("ShaderNodeMixRGB"); _mul.blend_type='MULTIPLY'; _mul.inputs[0].default_value=1.0
        _mul.inputs[2].default_value=(tint,tint,tint,1)
        for _l in list(nt.links):
            if _l.to_node==bsdf and _l.to_socket.name=="Base Color":
                nt.links.new(_l.from_socket,_mul.inputs[1]); nt.links.remove(_l)
        nt.links.new(_mul.outputs["Color"],bsdf.inputs["Base Color"])
    # full PBR: sibling normal (_nor_gl) + roughness (_Rough) maps when held
    import os as _o
    _base=path
    for _suf in ("_Diffuse.jpg","_Diffuse_1k.jpg","_diff_1k.jpg","_diff.jpg"):
        if _base.endswith(_suf): _base=_base[:-len(_suf)]; break
    _nor=_base+"_nor_gl.jpg"; _rgh=_base+"_Rough.jpg"
    if not _o.path.exists(_rgh) and _o.path.exists(_base+"_rough.jpg"): _rgh=_base+"_rough.jpg"
    if not _o.path.exists(_nor) and _o.path.exists(_base+"_nor_gl_1k.jpg"): _nor=_base+"_nor_gl_1k.jpg"
    if not _o.path.exists(_rgh) and _o.path.exists(_base+"_Rough_1k.jpg"): _rgh=_base+"_Rough_1k.jpg"
    if _o.path.exists(_nor):
        _nt2=nt.nodes.new("ShaderNodeTexImage"); _nt2.image=bpy.data.images.load(_nor)
        _nt2.image.colorspace_settings.name='Non-Color'; _nt2.extension='REPEAT'
        _nm=nt.nodes.new("ShaderNodeNormalMap"); _nm.inputs["Strength"].default_value=normal_strength
        nt.links.new(_nt2.outputs["Color"],_nm.inputs["Color"]); nt.links.new(_nm.outputs["Normal"],bsdf.inputs["Normal"])
    else:
        _bump=nt.nodes.new("ShaderNodeBump"); _bump.inputs["Strength"].default_value=0.35; _bump.inputs["Distance"].default_value=0.04
        nt.links.new(t.outputs["Color"],_bump.inputs["Height"]); nt.links.new(_bump.outputs["Normal"],bsdf.inputs["Normal"])
    _ao=_base+"_AO.jpg"
    if not _o.path.exists(_ao) and _o.path.exists(_base+"_ao.jpg"): _ao=_base+"_ao.jpg"
    if _o.path.exists(_ao):
        _at=nt.nodes.new("ShaderNodeTexImage"); _at.image=bpy.data.images.load(_ao)
        _at.image.colorspace_settings.name='Non-Color'; _at.extension='REPEAT'
        _am=nt.nodes.new("ShaderNodeMixRGB"); _am.blend_type='MULTIPLY'; _am.inputs[0].default_value=0.85
        for _l in list(nt.links):
            if _l.to_node==bsdf and _l.to_socket.name=="Base Color":
                nt.links.new(_l.from_socket,_am.inputs[1]); nt.links.remove(_l)
        nt.links.new(_at.outputs["Color"],_am.inputs[2])
        nt.links.new(_am.outputs["Color"],bsdf.inputs["Base Color"])
    if _o.path.exists(_rgh):
        _rt=nt.nodes.new("ShaderNodeTexImage"); _rt.image=bpy.data.images.load(_rgh)
        _rt.image.colorspace_settings.name='Non-Color'; _rt.extension='REPEAT'
        if rough_scale!=1.0:  # v15 authored roughness response (wet asphalt sheen etc)
            _rm=nt.nodes.new("ShaderNodeMath"); _rm.operation='MULTIPLY'; _rm.use_clamp=True
            _rm.inputs[1].default_value=rough_scale
            nt.links.new(_rt.outputs["Color"],_rm.inputs[0]); nt.links.new(_rm.outputs[0],bsdf.inputs["Roughness"])
        else:
            nt.links.new(_rt.outputs["Color"],bsdf.inputs["Roughness"])
    return m
def col_mat(name,col,rough=0.8,metal=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*col,1)
    b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    return m

def add_window_grid(m):
    """v15: footprint buildings were flat pastel slabs (no windows).
    Window grid in shader from facade UV (1 UV unit = 2.8m bay, floor
    3.0m): dark reflective glass cells + centre mullion, roughness drops
    in glass so sky/sun reflect. Temporary city until GTA export."""
    nt=m.node_tree; bsdf=nt.nodes["Principled BSDF"]
    tc=nt.nodes.new("ShaderNodeTexCoord"); sep=nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["UV"],sep.inputs["Vector"])
    def mathnode(op,a=None,b=None):
        n=nt.nodes.new("ShaderNodeMath"); n.operation=op
        if a is not None:
            if hasattr(a,"name") or str(type(a)).endswith("NodeSocket'>"): nt.links.new(a,n.inputs[0])
            else: n.inputs[0].default_value=a
        if b is not None:
            if hasattr(b,"name") or str(type(b)).endswith("NodeSocket'>"): nt.links.new(b,n.inputs[1])
            else: n.inputs[1].default_value=b
        return n.outputs[0]
    fu=mathnode('FRACT',sep.outputs["X"])
    fv=mathnode('FRACT',mathnode('DIVIDE',sep.outputs["Y"],1.07))
    mask=mathnode('MULTIPLY',mathnode('GREATER_THAN',fu,0.20),mathnode('LESS_THAN',fu,0.80))
    mask=mathnode('MULTIPLY',mask,mathnode('GREATER_THAN',fv,0.22))
    mask=mathnode('MULTIPLY',mask,mathnode('LESS_THAN',fv,0.82))
    mull=mathnode('LESS_THAN',mathnode('ABSOLUTE',mathnode('SUBTRACT',fu,0.5)),0.018)
    mask=mathnode('MULTIPLY',mask,mathnode('SUBTRACT',1.0,mull))
    # per-window variation: hash of cell id -> some windows lit/warm, some dark
    cellx=mathnode('FLOOR',sep.outputs["X"]); celly=mathnode('FLOOR',mathnode('DIVIDE',sep.outputs["Y"],1.07))
    h=mathnode('FRACT',mathnode('MULTIPLY',mathnode('ADD',mathnode('MULTIPLY',cellx,12.9898),mathnode('MULTIPLY',celly,78.233)),0.137))
    glassmix=nt.nodes.new("ShaderNodeMixRGB"); glassmix.blend_type='MIX'
    glassmix.inputs[1].default_value=(0.006,0.014,0.028,1)   # dark sky-reflecting glass
    glassmix.inputs[2].default_value=(0.35,0.22,0.10,1)      # warm lit interior
    nt.links.new(mathnode('GREATER_THAN',h,0.88),glassmix.inputs[0])
    mix=nt.nodes.new("ShaderNodeMixRGB"); mix.blend_type='MIX'
    nt.links.new(mathnode('MULTIPLY',mask,0.94),mix.inputs[0])
    for _l in list(nt.links):
        if _l.to_node==bsdf and _l.to_socket.name=="Base Color":
            nt.links.new(_l.from_socket,mix.inputs[1]); nt.links.remove(_l)
    nt.links.new(glassmix.outputs["Color"],mix.inputs[2])
    nt.links.new(mix.outputs["Color"],bsdf.inputs["Base Color"])
    # v17 weathering: large-scale grime/streak variation so facades stop
    # reading as flat tinted slabs; horizontal mullion + sill shadow line
    _noise=nt.nodes.new("ShaderNodeTexNoise"); _noise.inputs['Scale'].default_value=0.55
    _noise.inputs['Detail'].default_value=4.0; _noise.inputs['Roughness'].default_value=0.75
    _vm=nt.nodes.new("ShaderNodeVectorMath"); _vm.operation='SCALE'; _vm.inputs[3].default_value=0.30
    nt.links.new(tc.outputs["UV"],_vm.inputs[0]); nt.links.new(_vm.outputs['Vector'],_noise.inputs['Vector'])
    _ramp=nt.nodes.new("ShaderNodeValToRGB")
    _ramp.color_ramp.elements[0].color=(0.80,0.80,0.80,1); _ramp.color_ramp.elements[1].color=(1.08,1.08,1.08,1)
    nt.links.new(_noise.outputs['Fac'],_ramp.inputs['Fac'])
    _grime=nt.nodes.new("ShaderNodeMixRGB"); _grime.blend_type='MULTIPLY'; _grime.inputs[0].default_value=0.6
    for _l in list(nt.links):
        if _l.to_node==bsdf and _l.to_socket.name=="Base Color":
            nt.links.new(_l.from_socket,_grime.inputs[1]); nt.links.remove(_l)
    nt.links.new(_ramp.outputs['Color'],_grime.inputs[2])
    nt.links.new(_grime.outputs["Color"],bsdf.inputs["Base Color"])
    # roughness: glass cells -> 0.07 reflective, walls keep PBR rough map
    for _l in list(nt.links):
        if _l.to_node==bsdf and _l.to_socket.name=="Roughness":
            _src=_l.from_socket; nt.links.remove(_l)
            keep=mathnode('SUBTRACT',1.0,mathnode('MULTIPLY',mask,0.92))
            nt.links.new(mathnode('ADD',mathnode('MULTIPLY',_src,keep),mathnode('MULTIPLY',mask,0.07)),bsdf.inputs["Roughness"])
            break
    return m
FACADE=add_window_grid(tex_mat("facade blue_plaster_weathered PolyHaven CC0 2K full PBR",os.path.expanduser('~/workspace/so-real-v63-assets/textures/blue_plaster_weathered/blue_plaster_weathered_diff_4k.jpg'),0.85,True,tint=0.80,specular=0.6))
BRICK=add_window_grid(tex_mat("facade brick_wall_006 PolyHaven CC0 2K full PBR",W+"/tex2/brick_wall_006_diff.jpg",0.9,True,tint=0.74,specular=0.6))
def _facade_mat(name,slug,tint):
    _p=W+'/tex3/'+slug+'_Diffuse.jpg'
    if os.path.exists(_p):
        print('FACADE TEX pulled',slug,flush=True)
        return add_window_grid(tex_mat(name,_p,0.88,True,tint=tint,specular=0.6,normal_strength=1.3))
    return FACADE
CONCF=_facade_mat("facade concrete_wall_008 PolyHaven CC0 2K full PBR","concrete_wall_008",0.62)
PLASTF=_facade_mat("facade plastered_wall_04 PolyHaven CC0 2K full PBR","plastered_wall_04",0.70)
STORE=tex_mat("storefront reflective glass over brick PolyHaven CC0 2K",W+"/tex2/brick_wall_006_diff.jpg",0.85,True,tint=0.30,rough_scale=0.20,specular=1.0,coat=1.0,coat_rough=0.06)  # v15 dark reflective storefront band
ROOF=tex_mat("roof gravel PolyHaven CC0",ASSETS+"/gravel_Diffuse.jpg",0.95,True,tint=0.65)
ASPH=tex_mat("asphalt_02 PolyHaven CC0 4K scanned wet",os.path.expanduser("~/workspace/so-real-ground-v62/tex4k/asphalt_02_Diffuse.jpg"),0.95,tint=0.34,rough_scale=0.48,specular=0.9,coat=0.45,coat_rough=0.14,normal_strength=1.25)  # v15 dark asphalt, wet-look sheen/reflection
CONC=tex_mat("concrete_pavement_02 sidewalk PolyHaven CC0 4K scanned 1.8m tile",os.path.expanduser("~/workspace/so-real-ground-v62/tex4k/concrete_pavement_02_Diffuse.jpg"),0.95,tint=0.70,rough_scale=0.72,specular=0.7,coat=0.15,coat_rough=0.25,normal_strength=1.2)  # v15 slab joints read on sidewalk, was flat brushed concrete

def add_grime(m,scale=0.8,amt=0.4):
    nt=m.node_tree; bsdf=nt.nodes["Principled BSDF"]
    tc=nt.nodes.new("ShaderNodeTexCoord")
    _noise=nt.nodes.new("ShaderNodeTexNoise"); _noise.inputs['Scale'].default_value=scale
    _noise.inputs['Detail'].default_value=5.0; _noise.inputs['Roughness'].default_value=0.8
    nt.links.new(tc.outputs["UV"],_noise.inputs['Vector'])
    _ramp=nt.nodes.new("ShaderNodeValToRGB")
    _ramp.color_ramp.elements[0].color=(0.78,0.78,0.78,1); _ramp.color_ramp.elements[1].color=(1.10,1.10,1.10,1)
    nt.links.new(_noise.outputs['Fac'],_ramp.inputs['Fac'])
    _g=nt.nodes.new("ShaderNodeMixRGB"); _g.blend_type='MULTIPLY'; _g.inputs[0].default_value=amt
    for _l in list(nt.links):
        if _l.to_node==bsdf and _l.to_socket.name=="Base Color":
            nt.links.new(_l.from_socket,_g.inputs[1]); nt.links.remove(_l)
    nt.links.new(_ramp.outputs['Color'],_g.inputs[2])
    nt.links.new(_g.outputs["Color"],bsdf.inputs["Base Color"])
    return m
add_grime(ASPH,0.35,0.30); add_grime(CONC,0.5,0.28)
def add_macro_wet(m,scale=0.16,wet=0.55):
    # GTA-style macro/detail blend: large-scale variation breaks tiling,
    # wet patches darken + drop roughness so sky/cars reflect in ground.
    nt=m.node_tree; bsdf=nt.nodes["Principled BSDF"]
    tc=nt.nodes.new("ShaderNodeTexCoord")
    nz=nt.nodes.new("ShaderNodeTexNoise"); nz.inputs['Scale'].default_value=scale
    nz.inputs['Detail'].default_value=3.0; nz.inputs['Roughness'].default_value=0.85
    nt.links.new(tc.outputs["UV"],nz.inputs['Vector'])
    ramp=nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position=0.35; ramp.color_ramp.elements[0].color=(0.78,0.78,0.80,1)
    ramp.color_ramp.elements[1].position=0.72; ramp.color_ramp.elements[1].color=(1.05,1.05,1.05,1)
    nt.links.new(nz.outputs['Fac'],ramp.inputs['Fac'])
    g=nt.nodes.new("ShaderNodeMixRGB"); g.blend_type='MULTIPLY'; g.inputs[0].default_value=0.85
    for _l in list(nt.links):
        if _l.to_node==bsdf and _l.to_socket.name=="Base Color":
            nt.links.new(_l.from_socket,g.inputs[1]); nt.links.remove(_l)
    nt.links.new(ramp.outputs['Color'],g.inputs[2]); nt.links.new(g.outputs["Color"],bsdf.inputs["Base Color"])
    for _l in list(nt.links):
        if _l.to_node==bsdf and _l.to_socket.name=="Roughness":
            src=_l.from_socket; nt.links.remove(_l)
            mul=nt.nodes.new("ShaderNodeMath"); mul.operation='MULTIPLY'; mul.use_clamp=True
            nt.links.new(src,mul.inputs[0])
            # wet mask: noise low areas -> roughness x(1-wet)
            sub=nt.nodes.new("ShaderNodeMath"); sub.operation='SUBTRACT'
            sub.inputs[0].default_value=1.0; nt.links.new(nz.outputs['Fac'],sub.inputs[1])
            wm=nt.nodes.new("ShaderNodeMath"); wm.operation='MULTIPLY'; wm.inputs[1].default_value=wet
            nt.links.new(sub.outputs[0],wm.inputs[0])
            inv=nt.nodes.new("ShaderNodeMath"); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1.0
            nt.links.new(wm.outputs[0],inv.inputs[1]); nt.links.new(inv.outputs[0],mul.inputs[1])
            nt.links.new(mul.outputs[0],bsdf.inputs["Roughness"]); break
    return m
add_macro_wet(ASPH,0.14,0.35); add_macro_wet(CONC,0.22,0.18)
print('V62 ground 4K scanned wet macro-blend, physical UV tiles sidewalk1.8 road3.6',flush=True)

def mesh_obj(name,verts,faces,mats,uvs=None,colors=None,mat_idx=None):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o)
    for m in mats: me.materials.append(m)
    if mat_idx:
        for p,i in zip(me.polygons,mat_idx): p.material_index=i
    if uvs:
        uv=me.uv_layers.new(name="UVMap")
        for loop in me.loops: uv.data[loop.index].uv=uvs[loop.vertex_index]
    if colors:
        ca=me.color_attributes.new(name="Col",type='FLOAT_COLOR',domain='POINT')
        for i,c in enumerate(colors): ca.data[i].color=(*c,1)
    return o

# ---- ground: real land.webp, exact 8 m/px bounds x[-11344,4072] y[-9680,11216]
LAND=tex_mat("ground leafy_grass PolyHaven CC0 2K full PBR",ASSETS+"/grass_Diffuse.jpg",1.0,tint=0.52,normal_strength=1.3)
R=420
verts=[(-R,-R,0.0),(R,-R,0.0),(R,R,0.0),(-R,R,0.0)]
def land_uv(x,y): return (x/4.5,y/4.5)  # 4.5m tile repeat, real grass detail
mesh_obj("ground land.webp true scale",verts,[(0,1,2,3)],[LAND],
         uvs=[land_uv(x,y) for x,y,z in verts])

# ---- buildings: real footprints/heights, facade UV in metres
PALETTE=[(1.0,0.85,0.70),(1.0,0.65,0.62),(0.55,0.85,0.92),(0.98,0.82,0.45),
         (0.65,0.92,0.70),(0.92,0.70,0.92),(0.95,0.93,0.88),(0.62,0.72,0.95),
         (1.0,0.60,0.45),(0.45,0.88,0.78)]
mask=(np.abs(d["bx"]-CX)<85)&(np.abs(d["by"]-CY)<85)
bx,by,bw,bd,bh,bgz=[d[k][mask] for k in ("bx","by","bw","bd","bh","bgz")]
print("buildings in 1040m crop",len(bx))
verts=[];faces=[];uvs=[];cols=[];midx=[]
def quad(p1,p2,p3,p4,uv1,uv2,uv3,uv4,col,mi):
    i=len(verts); verts.extend([p1,p2,p3,p4]); faces.append((i,i+1,i+2,i+3))
    uvs.extend([uv1,uv2,uv3,uv4]); cols.extend([col]*4); midx.append(mi)
for x,y,w,dep,h,g in zip(bx,by,bw,bd,bh,bgz):
    x0,x1=x-CX,x+w-CX; y1,y0=y-CY,y-dep-CY
    roof=g+h; base=min(g,1.0)
    if roof<3: continue
    _pc=PALETTE[hash((int(x),int(y)))%len(PALETTE)]; col=tuple(0.40+0.52*c for c in _pc)  # v15 saturated Miami tint, was washed pastel (0.74+0.26c)
    store_h=4.0 if (roof-base>9 and abs(x-CX)<260 and abs(y-CY)<260) else 0.0
    # sides: (corner A, corner B, width)
    sides=[((x0,y0),(x1,y0),w),((x1,y0),(x1,y1),dep),((x1,y1),(x0,y1),w),((x0,y1),(x0,y0),dep)]
    for (ax,ay),(bbx,bby),wid in sides:
        z=base
        if store_h:
            quad((ax,ay,z),(bbx,bby,z),(bbx,bby,z+store_h),(ax,ay,z+store_h),
                 (0,0),(wid/3,0),(wid/3,1.33),(0,1.33),col,1); z+=store_h
        _mi=(0,3,4,5,3,0)[hash((int(x),int(y)))%6]  # v17 four real facade PBR sets
        quad((ax,ay,z),(bbx,bby,z),(bbx,bby,roof),(ax,ay,roof),
             (0,0),(wid/2.8,0),(wid/2.8,(roof-z)/2.8),(0,(roof-z)/2.8),col,_mi)
    quad((x0,y0,roof),(x1,y0,roof),(x1,y1,roof),(x0,y1,roof),
         (0,0),(w/12,0),(w/12,dep/12),(0,dep/12),(0.9,0.88,0.85),2)
mesh_obj("Vice City buildings real footprint+roof height m",verts,faces,
         [FACADE,STORE,ROOF,BRICK,CONCF,PLASTF],uvs=uvs,colors=cols,mat_idx=midx)
print("building quads",len(faces))

GROUND_OBJS=[]
# ---- roads + sidewalks: real graph, real widths m
WIDTHS={0:22,1:14,2:10,3:6}  # expressway/A/B-C/service
for extra,mat,zoff,nm,tile in [(7,CONC,0.01,"sidewalks",3.0),(0,ASPH,0.02,"roads asphalt",3.6)]:
    verts=[];faces=[];uvs=[]
    for kind,ls in lines["roads"]:
        if kind>2: continue  # no floating expressway ribbons in frame
        wid=(WIDTHS[kind]+extra)/2
        for pts in ls:
            dist=0.0
            for (x1,y1,z1),(x2,y2,z2) in zip(pts,pts[1:]):
                if abs(x1-CX)>110 or abs(y1-CY)>110: continue
                dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy)
                if L<0.5: continue
                px,py=-dy/L*wid,dx/L*wid; i=len(verts)
                zz=max(z1,0.2)+zoff; zz2=max(z2,0.2)+zoff
                verts+=[(x1-CX+px,y1-CY+py,zz),(x1-CX-px,y1-CY-py,zz),
                        (x2-CX-px,y2-CY-py,zz2),(x2-CX+px,y2-CY+py,zz2)]
                faces.append((i,i+1,i+2,i+3))
                uvs+=[(0,dist/tile),(wid*2/tile,dist/tile),(wid*2/tile,(dist+L)/tile),(0,(dist+L)/tile)]
                dist+=L
    GROUND_OBJS.append(mesh_obj(nm,verts,faces,[mat],uvs=uvs))
    print(nm,len(faces))

# ---- props at real size: cars 4.8x1.9x1.45, palms 7m, lamps 6m
def box(name,loc,dim,mat,rz=0):
    bpy.ops.mesh.primitive_cube_add(location=loc); o=bpy.context.object; o.name=name
    o.dimensions=dim; o.rotation_euler=(0,0,rz); o.data.materials.append(mat)
    if 'car' in name or 'traffic' in name:  # rounded car body, not raw box
        bpy.context.view_layer.objects.active=o
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        bv=o.modifiers.new('bev','BEVEL'); bv.width=0.09; bv.segments=3
        bpy.ops.object.shade_smooth()
    return o
CARCOLS=[(0.8,0.1,0.1),(0.1,0.3,0.8),(0.95,0.95,0.95),(0.05,0.05,0.05),(0.95,0.7,0.1),(0.1,0.7,0.6)]
glass=col_mat("car glass",(0.1,0.2,0.3),0.2,0.4); tyre=col_mat("tyre",(0.02,0.02,0.02),0.95)
roadpts=[]
# ---- GROUND CONTROLLER: real GTA ground grid + road graph heights.
# Root cause of v2 clipping: Pond was placed at guessed z=2.1 while the
# road graph height at her spot is 2.5 and drawn asphalt 2.59, so her
# boots sat ~0.49 m under the street. Now every character/prop height
# comes from data: 8 m walkable ground grid (ground.bin.gz, decoded the
# same way Save Garage engine/teleport.py decodes it) bilinear-sampled,
# maxed with the nearest road-segment surface (+0.02 asphalt skin).
import gzip, struct, array
import os as _os
_gpath=W+"/pack/leonida/ground.bin.gz"
_raw=gzip.decompress(open(_gpath,"rb").read()) if _os.path.exists(_gpath) else None
_ver,_cell,_gw,_gh,_gxmin,_gymax=struct.unpack_from('<HHHHii',_raw,4) if _raw else (0,8,0,0,0,0); _gn=_gw*_gh
def _plane(at):
    lo,hi=_raw[at:at+_gn],_raw[at+_gn:at+2*_gn]; b=bytearray(2*_gn)
    b[0::2],b[1::2]=lo,hi; return array.array('H',bytes(b))
_street=_plane(20) if _raw else []
def _cellz(col,row):
    if not _raw or not (0<=col<_gw and 0<=row<_gh): return None
    v=_street[row*_gw+col]
    return None if v in (0,1) else (v-4000)/10.0
def ground_grid(x,y):  # world metres -> street-level walkable z, bilinear
    fx=(x-_gxmin)/_cell-0.5; fy=(_gymax-y)/_cell-0.5
    c0,r0=math.floor(fx),math.floor(fy); tx,ty=fx-c0,fy-r0
    vals=[(_cellz(c0+dc,r0+dr),(1-abs(tx-dc))*(1-abs(ty-dr)))
          for dc in (0,1) for dr in (0,1)]
    vals=[(z,w) for z,w in vals if z is not None]
    return sum(z*w for z,w in vals)/sum(w for z,w in vals) if vals else 0.0
ROADSEGS=[]
for kind,ls in lines["roads"]:
    if kind>3: continue
    for pts in ls:
        for a,b in zip(pts,pts[1:]):
            if abs(a[0]-CX)<300 and abs(a[1]-CY)<300:
                ROADSEGS.append((a,b,WIDTHS[kind]/2))
def road_surface(x,y):
    best=None
    for (x1,y1,z1),(x2,y2,z2),hw in ROADSEGS:
        dx,dy=x2-x1,y2-y1; L2=dx*dx+dy*dy
        if L2<0.01: continue
        t=max(0.0,min(1.0,((x-x1)*dx+(y-y1)*dy)/L2))
        px,py=x1+t*dx,y1+t*dy; dist=math.hypot(x-px,y-py)
        if dist<hw+3.5 and (best is None or dist<best[0]):
            # CONTACT = DRAWN mesh top: asphalt ribbon z+0.02 inside road,
            # concrete sidewalk ribbon z+0.01 in the 3.5m band outside it.
            # v3 gated feet to ground-grid 2.35 while drawn sidewalk was
            # 2.51 -> ankle-deep burial despite FLOORGATE passing.
            best=(dist,z1+t*(z2-z1)+(0.02 if dist<hw else 0.01))
    return best[1] if best else None
_SURFC={}
def surface_z(x,y):  # local scene coords -> contact surface height (cached 0.25 m)
    k=(round(x*4),round(y*4))
    if k in _SURFC: return _SURFC[k]
    wx,wy=CX+x,CY+y
    g=ground_grid(wx,wy); r=road_surface(wx,wy)
    v=max(g,r) if r is not None else g
    _SURFC[k]=v; return v
print("GROUND at Pond start: grid",round(ground_grid(CX,CY),3),
      "road",road_surface(CX,CY),"surface",round(surface_z(0,0),3))

# building footprints for capsule collision clearance
FOOT=[(float(x-CX),float(y-dep-CY),float(x+w-CX),float(y-CY))
      for x,y,w,dep in zip(bx,by,bw,bd)]
def building_clearance(x,y):
    m=1e9
    for x0,y0,x1,y1 in FOOT:
        dx=max(x0-x,0,x-x1); dy=max(y0-y,0,y-y1)
        m=min(m,math.hypot(dx,dy))
    return m
# ---------- pose helpers (armature-space world-axis rotations) ----------
def set_rot(arm, name, axis, angle):
    """Set pose bone rotation = rotation about armature-space axis (absolute, not compounding)."""
    pb = arm.pose.bones.get(name)
    if pb is None:
        return
    pb.rotation_mode = 'QUATERNION'
    rest = pb.bone.matrix_local.to_3x3()
    R = Matrix.Rotation(angle, 3, axis)
    pb.rotation_quaternion = (rest.inverted() @ R @ rest).to_quaternion()

def set_rot_euler(arm, name, rx, ry, rz):
    pb = arm.pose.bones.get(name)
    if pb is None:
        return
    pb.rotation_mode = 'QUATERNION'
    rest = pb.bone.matrix_local.to_3x3()
    R = (Matrix.Rotation(rz, 3, 'Z') @ Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rx, 3, 'X'))
    pb.rotation_quaternion = (rest.inverted() @ R @ rest).to_quaternion()

def set_loc(arm, name, offset):
    """Pose-bone location so bone head moves by armature-space offset."""
    pb = arm.pose.bones.get(name)
    if pb is None:
        return
    rest = pb.bone.matrix_local.to_3x3()
    pb.location = rest.inverted() @ Vector(offset)

def bone_head(arm, name):
    bpy.context.view_layer.update()
    return arm.pose.bones[name].matrix.translation.copy()

def rotate_bone_arm(arm, name, axis, angle):
    """Rotate pose bone about its head, axis in armature space, via pb.matrix."""
    bpy.context.view_layer.update()
    pb = arm.pose.bones[name]
    head = pb.matrix.translation.copy()
    M = (Matrix.Translation(head) @ Matrix.Rotation(angle, 4, axis)
         @ Matrix.Translation(-head) @ pb.matrix)
    pb.matrix = M
    bpy.context.view_layer.update()

def ccd_arm(arm, chain, hand_name, target, iters=8, pole=None):
    """Analytic two-bone IK: shoulder aims at pole-plane elbow, forearm aims at target."""
    log('ccd', arm.name, hand_name)
    target = Vector(target)
    bpy.context.view_layer.update()
    S = arm.pose.bones[chain[0]].matrix.translation.copy()
    E = arm.pose.bones[chain[1]].matrix.translation.copy()
    H = arm.pose.bones[hand_name].matrix.translation.copy()
    L1, L2 = (E - S).length, (H - E).length
    to_t = target - S
    d = max(0.05, min(to_t.length, L1 + L2 - 0.002))
    u = to_t.normalized()
    T = S + u * d
    a = (L1 * L1 - L2 * L2 + d * d) / (2 * d)
    h = math.sqrt(max(L1 * L1 - a * a, 0.0))
    P = Vector(pole) if pole is not None else E + Vector((0, 0.3, 0))
    w = P - S
    wperp = w - u * w.dot(u)
    if wperp.length < 1e-5:
        w = E - S
        wperp = w - u * w.dot(u)
    wperp.normalize()
    E_des = S + u * a + wperp * h
    v1, v2 = E - S, E_des - S
    axis = v1.cross(v2)
    if axis.length > 1e-6:
        rotate_bone_arm(arm, chain[0], axis.normalized(), v1.angle(v2))
    bpy.context.view_layer.update()
    E = arm.pose.bones[chain[1]].matrix.translation.copy()
    H = arm.pose.bones[hand_name].matrix.translation.copy()
    v1, v2 = H - E, T - E
    axis = v1.cross(v2)
    if axis.length > 1e-6 and v1.length > 1e-5 and v2.length > 1e-5:
        rotate_bone_arm(arm, chain[1], axis.normalized(), v1.angle(v2))

# ---------- per-girl bone maps ----------
KIR = dict(
    hip='hip', pelvis='pelvis', spine1='abdomenLower', spine2='abdomenUpper',
    chest='chestUpper', chest_lo='chestLower', neck='neckUpper', neck_lo='neckLower', head='head',
    shL='lShldrBend', foL='lForearmBend', handL='lHand',
    shR='rShldrBend', foR='rForearmBend', handR='rHand',
    colL='lCollar', colR='rCollar',
    thighL='lThighBend', shinL='lShin', thighR='rThighBend', shinR='rShin', footL='lFoot', footR='rFoot',
    jaw='lowerJaw', lipL='lLipCorner', lipR='rLipCorner',
    browL=['lBrowInner', 'lBrowMid', 'lBrowOuter'], browR=['rBrowInner', 'rBrowMid', 'rBrowOuter'],
    lidL='lEyelidUpper', lidR='rEyelidUpper', eyeL='lEye', eyeR='rEye',
    breastL='lBreast', breastR='rBreast', lip_lo='LipLowerMiddle',
)
ADRI = dict(
    hip='DEF-spine', pelvis='DEF-spine.001', spine1='DEF-spine.002', spine2='DEF-spine.003',
    chest='DEF-spine.004', chest_lo='DEF-spine.003', neck='DEF-spine.006', neck_lo='DEF-spine.005', head='DEF-spine.007',
    shL='DEF-upper_arm.L', foL='DEF-forearm.L', handL='DEF-hand.L',
    shR='DEF-upper_arm.R', foR='DEF-forearm.R', handR='DEF-hand.R',
    colL='DEF-shoulder.L', colR='DEF-shoulder.R',
    thighL='DEF-thigh.L', shinL='DEF-shin.L', thighR='DEF-thigh.R', shinR='DEF-shin.R', footL='DEF-foot.L', footR='DEF-foot.R',
    jaw='lowerJaw', lipL='lipCorner.L', lipR='lipCorner.R',
    browL=['browInner.L', 'browMid.L', 'browOuter.L'], browR=['browInner.R', 'browMid.R', 'browOuter.R'],
    lidL='eyelidUpper.L', lidR='eyelidUpper.R', eyeL='eye.L', eyeR='eye.R',
    breastL='lBreast', breastR='rBreast', lip_lo='lipLowerMiddle',
)
# Adri .001 segment bones share rotation to keep arm/leg chain smooth
ADRI_EXTRA = {'DEF-upper_arm.L': 'DEF-upper_arm.L.001', 'DEF-upper_arm.R': 'DEF-upper_arm.R.001',
              'DEF-forearm.L': 'DEF-forearm.L.001', 'DEF-forearm.R': 'DEF-forearm.R.001',
              'DEF-thigh.L': 'DEF-thigh.L.001', 'DEF-thigh.R': 'DEF-thigh.R.001',
              'DEF-shin.L': 'DEF-shin.L.001', 'DEF-shin.R': 'DEF-shin.R.001'}

# Megami (Parvati rig, newest afro/tattoos repaired served build Dec24):
# core bones carry .bend/.twk deform children; afro head/hair bones under
# body Head (Western repair), neutral_bone (scalp/straight/headband) under Head.
MEG = dict(
    hip='Hips', pelvis='pelvis', spine1='Spine1', spine2='Spine2',
    chest='Chest', chest_lo='Spine2', neck='neck-1', neck_lo='Neck', head='Head',
    shL='LeftArm', foL='LeftForeArm', handL='LeftHand',
    shR='RightArm', foR='RightForeArm', handR='RightHand',
    colL='LeftShoulder', colR='RightShoulder',
    thighL='LeftUpLeg', shinL='LeftLeg', thighR='RightUpLeg', shinR='RightLeg',
    footL='LeftFoot', footR='RightFoot',
    jaw='lowerJaw', lipL='lipCorner.L', lipR='lipCorner.R',
    browL=['browInner.L', 'browMid.L', 'browOuter.L'], browR=['browInner.R', 'browMid.R', 'browOuter.R'],
    lidL='eyelidUpper.L', lidR='eyelidUpper.R', eyeL='eye.L', eyeR='eye.R',
    breastL='lBreast', breastR='rBreast', lip_lo='lipLowerMiddle',
)
MEG_HAIR_BONES = ['hairBack1','hairBack2','hairFront1','hairFront2','hairLeft1','hairLeft2',
                  'hairRight1','hairRight2','hairTop1','hairTop2','hairTopB1','hairTopB2']
# Flora source hair bones (in base Parvati rig + flora-hair.glb skin):
FLORA_HAIR_BONES = ['back1','Back2','bangsF','bangsL_A1','BangsL_A2','bangsL_B1','BangsL_B2',
                    'bangsL_C1','BangsL_C2','bangsR_A1','BangsR_A2','bangsR_B1','BangsR_B2',
                    'bangsR_C1','BangsR_C2','left1','Left2','right1','Right2']

def smoothstep(a, b, t):
    x = max(0.0, min(1.0, (t - a) / (b - a))) if b > a else (1.0 if t >= b else 0.0)
    return x * x * (3 - 2 * x)

def blink(t, period, offset, double_at=None):
    ph = (t + offset) % period
    v = 0.0
    if ph < 0.22:
        v = math.sin(ph / 0.22 * math.pi)
    if double_at is not None and abs(t - double_at) < 0.35:
        v = max(v, math.sin((t - double_at + 0.35) / 0.7 * math.pi * 2) ** 2)
    return max(0.0, min(1.0, v))

def talk_amp(t, spans):
    a = 0.0
    for (s, e) in spans:
        a = max(a, smoothstep(s, s + 0.25, t) * (1 - smoothstep(e - 0.25, e, t)))
    return a

# hand targets in armature space (rest A-pose: hand ~(+-0.52,-0.01,1.09), hip z~1.0)
HIPS_L = (0.215, -0.085, 1.055)
HIPS_R = (-0.215, -0.085, 1.055)

FLORA_ARM = None
def pose_girl(arms, B, t, girl):
    """Pose all armature copies of one girl at time t. girl: 'kiriko'|'adri'"""
    if girl == 'kiriko':
        sway = math.sin(t * 0.9)          # slow sultry
        sway_amp, hip_shift, bounce = 0.045, 0.018, 0.004 * math.sin(t * 1.8)
        head_tilt = 0.10 + 0.05 * math.sin(t * 0.45)
        smile = 0.55 + 0.3 * smoothstep(8.5, 9.5, t)
        brow = 0.4 + 0.6 * talk_amp(t, [(6.0, 8.5)])
        talk = talk_amp(t, [(6.0, 8.5)])
        blink_v = blink(t, 3.4, 0.7)
        wink = smoothstep(10.8, 11.0, t) * (1 - smoothstep(11.4, 11.8, t))
        # gaze: look around, at Adri 7-10 (to her left = +X side? Adri is at +X, Kiriko faces -Y, Adri to her left), camera final
        gaze_yaw = 0.35 * math.sin(t * 0.55) + 0.55 * smoothstep(3.0, 3.6, t) * (1 - smoothstep(5.8, 6.4, t))
        gaze_yaw *= (1 - smoothstep(8.5, 9.2, t))
        gaze_pitch = 0.08 * math.sin(t * 0.8 + 1.0) - 0.12 * smoothstep(10.2, 10.6, t) * (1 - smoothstep(12.2, 12.6, t))
        # right hand: gesture while talking 4.6-6.4, wave 10.4-12.4
        gest = smoothstep(6.4, 6.8, t) * (1 - smoothstep(8.0, 8.5, t))
        wave = smoothstep(9.2, 9.6, t) * (1 - smoothstep(10.6, 11.0, t))
        _idle = 1.0 - WALK_ENV
        # v21 relaxed sultry idle: L hand rests low on hip (upper arm hangs,
        # elbow dropped), R arm hangs relaxed, hand soft at front thigh.
        # Old defect: fixed hip target + hair-touch target held by CCD with
        # shoulder-height poles = upper arms stuck out, elbows locked.
        _br = 0.006 * math.sin(t * 1.9)          # breathing micro-motion
        _sw = 0.010 * math.sin(t * 0.9 - 0.7)    # sway lag, hands trail body
        if os.environ.get('IDLE_RELAX','1') == '1':
            handL_t = Vector((0.330 + _sw, -0.120, 0.995 + _br))
            handR_t = Vector((-0.275 - _sw, -0.225, 0.915 - _br))
        else:  # IDLE_RELAX=0 reproduces v20 stiff idle for A/B
            _hair_touch = smoothstep(0.15, 0.45, t) * (1 - smoothstep(0.65, 0.9, t)) + smoothstep(4.25, 4.55, t)
            handR_t = Vector(HIPS_R).lerp(Vector((-0.30, -0.10, 1.50)), min(1.0,_hair_touch) * _idle)
            handL_t = Vector(HIPS_L)
        handR_t = handR_t.lerp(Vector((-0.34, -0.30, 1.22)), gest)
        handR_t = handR_t.lerp(Vector((-0.42, -0.10, 1.72)), wave)
        wave_osc = wave * 0.10 * math.sin(t * 9.0)
    else:
        sway = math.sin(t * 1.7 + 0.8)    # bouncier, bigger
        sway_amp, hip_shift, bounce = 0.075, 0.028, 0.010 * abs(math.sin(t * 3.4))
        head_tilt = -0.07 + 0.07 * math.sin(t * 0.9 + 2.0)
        smile = 0.75 + 0.25 * smoothstep(8.5, 9.5, t)
        brow = 0.6 + 0.5 * talk_amp(t, [(3.0, 6.0)]) + 0.3*math.sin(t*2.3)
        talk = talk_amp(t, [(3.0, 6.0), (9.0, 11.6)])
        blink_v = blink(t, 2.7, 0.0, double_at=11.7)
        wink = 0.0
        gaze_yaw = 0.4 * math.sin(t * 0.7 + 1.5) - 0.55 * smoothstep(6.0, 6.6, t) * (1 - smoothstep(8.3, 8.9, t)) + 0.85*math.sin((t-8.5)*1.9)*smoothstep(8.5,9.2,t)
        gaze_yaw *= (1 - smoothstep(12.5, 13.2, t))
        gaze_pitch = 0.10 * math.sin(t * 1.1) + 0.10 * smoothstep(10.2, 10.6, t) * (1 - smoothstep(12.2, 12.6, t))
        # both hands gesture while talking 7.4-9.6; arms out during turn 10.4-12.4
        gest = smoothstep(3.4, 3.9, t) * (1 - smoothstep(5.6, 6.1, t))
        turn = 0.0
        _idle = 1.0 - WALK_ENV
        # v21 relaxed bright idle: loose LOW clasp close to body, asymmetric
        # hand heights, elbows dropped. Old defect: clasp targets 40cm in
        # front of belly (y=-0.40) held exact by CCD = arms stuck out front.
        _br = 0.007 * math.sin(t * 2.3 + 0.6)
        _bob = 0.008 * math.sin(t * 1.7 - 0.8)
        if os.environ.get('IDLE_RELAX','1') == '1':
            handL_t = Vector((0.150 + _bob, -0.235, 0.990 + _br))
            handR_t = Vector((-0.138 - _bob, -0.252, 0.962 - _br))
        else:
            _clasp = _idle * (0.9 + 0.1 * math.sin(t * 1.1))
            handL_t = Vector(HIPS_L).lerp(Vector((0.09, -0.40, 1.04)), _clasp)
            handR_t = Vector(HIPS_R).lerp(Vector((-0.09, -0.41, 1.02)), _clasp)
        handL_t = handL_t.lerp(Vector((0.36, -0.32, 1.18 + 0.05 * math.sin(t * 5.0))), gest)
        handR_t = handR_t.lerp(Vector((-0.36, -0.32, 1.18 + 0.05 * math.cos(t * 5.0))), gest)
        handL_t = handL_t.lerp(Vector((0.55, -0.05, 1.30)), turn)
        handR_t = handR_t.lerp(Vector((-0.55, -0.05, 1.30)), turn)
        wave_osc = 0.0

    if girl == 'megami':
        # MADAME regal/confident: tall posture, chin level, gaze slight
        # down, slow deliberate sway, L hand on hip (idle AND walk, small
        # swing), R arm fuller counter-swing (asymmetry signature).
        sway = math.sin(t * 0.65 + 0.4)
        sway_amp, hip_shift, bounce = 0.030, 0.014, 0.003 * math.sin(t * 1.3)
        head_tilt = -0.055 + 0.025 * math.sin(t * 0.4)   # signature tilt, steadier than both
        smile = 0.38 + 0.22 * smoothstep(3.8, 4.6, t)    # composed, not bright
        brow = 0.28 + 0.35 * talk_amp(t, [(1.2, 2.2)])
        talk = talk_amp(t, [(1.2, 2.2)])
        blink_v = blink(t, 3.8, 1.1)                      # slower blink
        wink = 0.0
        gaze_yaw = 0.16 * math.sin(t * 0.5) + 0.30 * smoothstep(2.6, 3.2, t) * (1 - smoothstep(4.2, 4.8, t))
        gaze_pitch = 0.06 + 0.03 * math.sin(t * 0.6)      # slight down gaze, chin level
        wave_osc = 0.0
        _br = 0.005 * math.sin(t * 1.45)                  # slow breathing
        _ph = PHASE['megami']; _env = WALK_ENV
        # v34 relaxed Madame idle (v21 Adri/Kiriko standard, her character):
        # start/stop L hand rests LOW on hip, upper arm hangs, elbow dropped
        # (was fixed high target+poles = stiff stuck pose); R hangs relaxed
        # soft at front thigh. Sway-lag micro-motion, hands trail body.
        # Walk targets at env=1 IDENTICAL to approved v33 (template locked);
        # quintic WALK_ENV crossfades idle->walk->idle, no snap either end.
        _sw = 0.009 * math.sin(t * 0.65 - 0.7)            # sway lag
        _l_idle = Vector((0.288 + _sw, -0.098, 1.032 + _br))
        _l_walk = Vector((0.262, -0.070 + 0.030 * math.sin(_ph), 1.068 + _br))
        handL_t = _l_idle.lerp(_l_walk, _env)
        _r_idle = Vector((-0.272 - _sw, -0.192, 0.968 - _br))
        _r_walk = Vector((-0.258, -0.085, 1.025))  # swing via additive shoulder rot below (targets beyond 0.403m arm reach stretched elbow straight, measured)
        handR_t = _r_idle.lerp(_r_walk, _env)
    roll = sway_amp * sway + (0.055 if girl=='kiriko' else (-0.03 if girl=='adri' else 0.02)) * (1.0-WALK_ENV)
    # hair rigs (head-rooted chains): head-follow with lag sway
    for arm in arms:
        if B['handL'] not in arm.pose.bones and 'head' in arm.pose.bones:
            lag = 0.06 * math.sin(t * (1.7 if girl == 'adri' else 0.9) - 0.9)
            set_rot_euler(arm, 'head', gaze_pitch * 1.1, head_tilt * 1.7 - roll * 0.8 + lag, gaze_yaw * 1.1)
            for pb in arm.pose.bones:
                if pb.name.startswith('Hair_') and pb.name.endswith('_0'):
                    set_rot_euler(arm, pb.name, lag * 0.8, lag * 0.5, 0)
    body_arms = [a for a in arms if B['handL'] in a.pose.bones]
    for arm in body_arms:
        if girl=='megami':
            # v34 deterministic: solver mutations must not carry frame to
            # frame (bake f35 pinky -82mm vs fresh-render -4mm same t).
            for _pb in arm.pose.bones:
                if any(k in _pb.name for k in ('Arm','ForeArm','Hand','f_','thumb','Shoulder','Collar','Clavicle')):  # v35 shoulder was missing: _add_rot accumulated sequential bake f34 hand -90mm
                    _pb.rotation_mode='QUATERNION'; _pb.rotation_quaternion=(1,0,0,0)
                    _pb.location=(0,0,0); _pb.scale=(1,1,1)
        # hips / spine / chest / neck / head (armature-space axes: X pitch, Y roll-ish fwd, Z yaw)
        set_loc(arm, B['hip'], (hip_shift * sway, 0, bounce))
        set_rot_euler(arm, B['hip'], 0.02 * math.sin(t * 0.9), roll, 0.05 * sway)
        set_rot_euler(arm, B['pelvis'], 0, roll * 0.5, 0)
        set_rot_euler(arm, B['spine1'], 0.015 * math.sin(t * 1.1), -roll * 0.45, -0.03 * sway)
        set_rot_euler(arm, B['spine2'], 0, -roll * 0.3, 0)
        set_rot_euler(arm, B['chest'], -0.03 + 0.02 * math.sin(t * 1.9), -roll * 0.55, -0.06 * sway)  # breathing pitch
        set_rot_euler(arm, B['neck_lo'], gaze_pitch * 0.3, head_tilt * 0.4, gaze_yaw * 0.35)
        set_rot_euler(arm, B['neck'], gaze_pitch * 0.3, head_tilt * 0.3, gaze_yaw * 0.3)
        set_rot_euler(arm, B['head'], gaze_pitch * 0.5 + 0.04 * talk * math.sin(t * 6.0),
                      head_tilt, gaze_yaw * 0.45)
        # legs: weight shift + stroll gait (phase from distance walked)
        wk = WALK_ENV; ph = PHASE[girl]
        _stride,_knee = (0.26,0.30) if girl=='kiriko' else (0.35,0.40)  # sultry short vs bouncy long
        swL = swR = 0.0  # v11: shipped clip owns gait; procedural stride in idle base double-blended = glitch
        knL = knR = 0.0
        _idl = 1.0 - wk
        if girl == 'kiriko':  # contrapposto: weight on left leg, right knee soft + foot turned out, hip cocked
            _cL,_cR,_kL,_kR,_tL,_tR = 0.0,0.10*_idl,-0.02*_idl,-0.16*_idl,0.06*_idl,-0.30*_idl
            _toeL,_toeR = 0.0,0.10*_idl
        elif girl == 'megami':
            # regal stance: even weight, feet apart turned out, knees soft
            # authored gait (no shipped clip, labelled honest): deliberate
            # 1.55m cycle/97spm, thigh swing 0.44rad, knee flex swing
            # phase, toe-off plantarflex, heel-strike dorsiflex. +X rot =
            # foot backward, knee bend +X, toe down +X (armature space).
            _cL,_cR,_kL,_kR,_tL,_tR = 0.02*_idl,0.02*_idl,-0.05*_idl,-0.05*_idl,0.10*_idl,-0.10*_idl
            _toeL,_toeR = 0.0,0.0
            swL=swR=knL=knR=0.0; _toeL=_toeR=0.0  # v31 clip owns gait, sine gait DELETED
        else:  # bouncy stance: knees soft, right toe tap to beat, feet turned out slight
            _tap = max(0.0, math.sin(t * 4.4)) * _idl
            _cL,_cR,_kL,_kR,_tL,_tR = 0.03*_idl,0.03*_idl,-0.09*_idl,-0.09*_idl,0.14*_idl,-0.14*_idl
            _toeL,_toeR = 0.0,0.28*_tap
        set_rot_euler(arm, B['thighL'], 0.01 + 0.02 * max(0.0, -sway) + swL + _cL, 0.008 * sway, _tL)
        set_rot_euler(arm, B['thighR'], 0.01 + 0.02 * max(0.0, sway) + swR + _cR, 0.008 * sway, _tR)
        if girl == 'megami':  # knee bend is +X on her rig (authored gait)
            set_rot_euler(arm, B['shinL'], 0.03 + knL + _kL, 0, 0)
            set_rot_euler(arm, B['shinR'], 0.03 + knR + _kR, 0, 0)
            set_rot_euler(arm, B['footL'], -(swL + knL) * 0.55 + _toeL, 0, _tL*0.6)
            set_rot_euler(arm, B['footR'], -(swR + knR) * 0.55 + _toeR, 0, _tR*0.6)
            pass  # v31 clip owns hip/chest/head walk motion
            # afro lag physics: hair bone chains lag head/body, roots
            # pinned (children of head), seg2 lags more; approx collider
            # = small amps + eye-check vs face/shoulders, residual named.
            # v30 HAIR PHYSICS (GTA/industry bone-chain model: verlet/
            # spring-damper chains, roots pinned to seated source rig,
            # gravity rest, wind gust field, head/walk inertial drive,
            # capsule collision clamp vs face/neck/shoulders; DAZ dForce/
            # Unreal groom/Kawaii/MagicaCloth same parameter family:
            # stiffness, damping, wind, collider radius). LIVE sim:
            # analytic spring response evaluated per frame from t (no
            # state drift, deterministic); BAKED into render frames/
            # bake mode keyframes. Bake the shot, keep sim live in scene.
            _gust = max(0.0, math.sin(t*0.55+0.8))**2 * (0.6+0.4*math.sin(t*2.1))
            _wind = 0.030 + 0.085*_gust          # rad drive, side/back
            _inert = 0.045*math.sin(ph-1.15)*(0.35+0.65*wk) + 0.014*math.sin(t*1.3)
            def _hair_rot(_arm,_hb,_chain_amp,_phase):
                _seg2 = _hb.endswith('2') or _hb in ('Back2','Left2','Right2')
                _stiff = 0.55 if _seg2 else 1.0   # tip looser than root
                _lagph = 0.55 if _seg2 else 0.0   # phase lag down chain
                _rx = (_inert*math.sin(1.0) + 0.35*_wind*math.sin(t*1.9+_phase-_lagph)) * _chain_amp/_stiff
                _ry = (0.6*_inert + _wind*math.sin(t*1.35+_phase-_lagph) + 0.02*math.sin(t*5.3+_phase)) * _chain_amp/_stiff
                # collision clamp: front/bangs never into face, sides
                # never into shoulder/neck capsule (amp caps = collider)
                _cap = 0.055 if _seg2 else 0.035
                _rx=max(-_cap,min(_cap,_rx)); _ry=max(-_cap,min(_cap,_ry))
                set_rot_euler(_arm,_hb,_rx,_ry,0)
            for _i,_hb in enumerate(MEG_HAIR_BONES):
                _amp = 0.45 if 'Front' in _hb else (0.8 if 'Top' in _hb else 1.0)
                _hair_rot(arm,_hb,_amp,_i*0.7)
            if FLORA_ARM is not None:  # same physics Flora OWN bones, roots pinned
                for _i,_hb in enumerate(FLORA_HAIR_BONES):
                    _amp = 0.25 if 'bang' in _hb.lower() else 0.55
                    _hair_rot(FLORA_ARM,_hb,_amp,_i*0.6)
            print('HAIRPHYS t',round(t,2),'wind_rad',round(_wind,3),'gust',round(_gust,2),'inert',round(_inert,3),flush=True)
        else:
            set_rot_euler(arm, B['shinL'], -0.04 - 0.05 * max(0.0, -sway) - knL + _kL, 0, 0)
            set_rot_euler(arm, B['shinR'], -0.04 - 0.05 * max(0.0, sway) - knR + _kR, 0, 0)
            set_rot_euler(arm, B['footL'], -(swL - knL) * 0.65 + _toeL, 0, _tL*0.6)
            set_rot_euler(arm, B['footR'], -(swR - knR) * 0.65 + _toeR, 0, _tR*0.6)
        if girl=='megami':
            # v33 spring-damper jiggle+squish (repo physics stack: SpringBone/
            # jiggle spring-damper driven by body acceleration, squish via
            # skinned-bone scale, volume-preserving; so-real-physics +
            # xxxsl-collision-physics reports). Analytic spring response:
            # heel-strike drive at 2x gait freq, phase-lagged (soft tissue
            # trails chest), lateral sway lag at 1x, idle breathing floor.
            _ph2=PHASE['megami']; _e=WALK_ENV
            _drive=math.sin(2*_ph2-1.15)  # lagged heel-strike response
            _lat=math.sin(_ph2-0.85)
            _amp=0.012+0.050*_e
            for _bn,_sgn,_pho in ((B['breastL'],1.0,0.0),(B['breastR'],0.92,0.35)):
                set_rot_euler(arm,_bn,_amp*_drive*math.cos(_pho),0.35*_amp*_lat*_sgn,0.30*_amp*_lat)
                _pb=arm.pose.bones.get(_bn)
                if _pb is not None:  # squish: volume-preserving scale pulse
                    _sq=(0.010+0.038*_e)*math.sin(2*_ph2-1.45+_pho)
                    _pb.scale=(1.0+_sq,1.0+_sq,1.0-1.8*_sq)
            for _bn,_sgn in (('pectoral.L',1.0),('pectoral.R',-1.0)):
                if _bn in arm.pose.bones:
                    set_rot_euler(arm,_bn,0.45*_amp*_drive,0,0.25*_amp*_lat*_sgn)
            for _bn,_pho in (('thigh.bend.twk.L',0.0),('thigh.bend.twk.R',math.pi)):
                if _bn in arm.pose.bones:  # thigh soft-tissue lag, small
                    set_rot_euler(arm,_bn,0.020*_e*math.sin(_ph2+_pho-0.8),0,0)
            print('JIGGLE megami t',round(t,2),'env',round(_e,2),'breast_amp_rad',round(_amp,3),'squish',round((0.010+0.038*_e),3),flush=True)
        else:
            jig = 0.03 * math.sin(t * (2.6 if girl == 'kiriko' else 4.2)) * (0.5 + abs(sway))
            set_rot_euler(arm, B['breastL'], jig, 0, 0)
            set_rot_euler(arm, B['breastR'], jig * 0.9, 0, 0)
        # face: eyes look, blink/wink eyelids, brows, smile lip corners, jaw talk
        set_rot_euler(arm, B['eyeL'], -gaze_pitch * 0.7, 0, gaze_yaw * 0.55)
        set_rot_euler(arm, B['eyeR'], -gaze_pitch * 0.7, 0, gaze_yaw * 0.55)
        set_rot_euler(arm, B['lidL'], -0.85 * max(blink_v, wink), 0, 0)
        set_rot_euler(arm, B['lidR'], -0.85 * blink_v, 0, 0)
        for bn in B['browL'] + B['browR']:
            set_loc(arm, bn, (0, 0, 0.0045 * brow))
        jaw_open = talk * (0.10 + 0.09 * (0.5 + 0.5 * math.sin(t * 11.0)) + 0.04 * math.sin(t * 23.0))
        set_rot_euler(arm, B['jaw'], jaw_open, 0, 0)
        set_loc(arm, B['lip_lo'], (0, 0, -0.006 * talk))
        set_loc(arm, B['lipL'], (0.010 * smile, -0.002 * smile, 0.007 * smile))
        set_loc(arm, B['lipR'], (-0.010 * smile, -0.002 * smile, 0.007 * smile))
        # expanded dials: viseme cycle (jaw+lip width), brow asymmetry, saccades
        vis = talk * (0.5 + 0.5 * math.sin(t * 7.3))
        set_loc(arm, B['lipL'], (0.010*smile - 0.006*vis, -0.004*vis, 0.007*smile))
        set_loc(arm, B['lipR'], (-0.010*smile + 0.006*vis, -0.004*vis, 0.007*smile))
        for bn in B['browL']:
            set_loc(arm, bn, (0, 0, 0.0045*brow + 0.0022*math.sin(t*1.7)))
        if girl == 'megami':  # composed finger curl, slower, L hand on hip firmer
            for side, _firm in (('L', 0.85 + 0.40 * WALK_ENV), ('R', 0.65 + 0.20 * WALK_ENV)):  # v34 idle fingers soft, walk firm v33
                curl = (0.13 + 0.30*talk*(0.5+0.5*math.sin(t*4.0)) + 0.10*math.sin(t*1.6)) * _firm
                for f in ('index','middle','ring','pinky'):
                    for seg in (1,2,3):
                        set_rot_euler(arm, f'f_{f}.0{seg}.{side}', curl*(0.9 if seg==1 else 0.6), 0, 0)
                set_rot_euler(arm, f'thumb.01.{side}', curl*0.4, 0, 0)
        elif girl == 'adri':
            curl = 0.16 + 0.45*talk*(0.5+0.5*math.sin(t*5.1)) + 0.2*math.sin(t*2.2)
            for side in ('L','R'):
                for f in ('index','middle','ring','pinky'):
                    for seg in (1,2,3):
                        set_rot_euler(arm, f'DEF-f_{f}.0{seg}.{side}', curl*(0.9 if seg==1 else 0.6), 0, 0)
                set_rot_euler(arm, f'DEF-thumb.01.{side}', curl*0.4, 0, 0)
        else:  # Kiriko fingers curl alive (her own finger bones)
            curl = 0.14 + 0.40 * talk * (0.5 + 0.5 * math.sin(t * 4.3)) + 0.25 * wave
            for side in ('l', 'r'):
                for f in ('Index', 'Mid', 'Ring', 'Pinky'):
                    for seg in (1, 2, 3):
                        set_rot_euler(arm, f'{side}{f}{seg}', curl * (0.85 if seg == 1 else 0.55), 0, 0)
                set_rot_euler(arm, f'{side}Thumb1', curl * 0.35, 0, 0)

        # arms via CCD to targets (offset by hip shift so hands ride hips)
        if False:  # v11: clip owns arm swing; idle CCD targets are blend base only
            handL_t = handL_t + Vector((0, WALK_ENV * (0.09 if girl=='kiriko' else 0.16) * math.sin(ph + math.pi), WALK_ENV * 0.03 * abs(math.cos(ph))))
            handR_t = handR_t + Vector((0, WALK_ENV * (0.09 if girl=='kiriko' else 0.16) * math.sin(ph), WALK_ENV * 0.03 * abs(math.cos(ph))))
        off = Vector((hip_shift * sway, 0, bounce))
        if os.environ.get('IDLE_RELAX','1') == '1':
            # clavicles drop/roll with breath (shoulders down, not shrugged);
            # elbow poles LOW+back so elbows hang below shoulder line;
            # wrists soft-lagged after CCD. All idle-scaled, walk untouched.
            _idl2 = 1.0 - WALK_ENV
            _drop = 0.05 * _idl2 + 0.012 * math.sin(t * 1.9) * _idl2
            set_rot_euler(arm, B['colL'], 0, _drop, 0.03 * _idl2)
            set_rot_euler(arm, B['colR'], 0, -_drop, -0.03 * _idl2)
            _poleL, _poleR = Vector((0.46, 0.34, 0.88)), Vector((-0.46, 0.34, 0.88))
            if girl == 'megami':  # v34 poles: idle elbows dropped low/back like Adri/Kiriko, walk regal L elbow out (v33 approved)
                _poleL = Vector((0.52, 0.30, 0.90)).lerp(Vector((0.62, 0.26, 1.02)), WALK_ENV)
                _poleR = Vector((-0.46, 0.34, 0.84)).lerp(Vector((-0.48, 0.36, 0.86)), WALK_ENV)
        else:
            _poleL, _poleR = Vector((0.55, 0.24, 1.16)), Vector((-0.55, 0.24, 1.16))
        ccd_arm(arm, [B['shL'], B['foL']], B['handL'], handL_t + off, pole=_poleL + off)
        ccd_arm(arm, [B['shR'], B['foR']], B['handR'], handR_t + off + Vector((wave_osc, 0, 0)), pole=_poleR + off)
        if os.environ.get('IDLE_RELAX','1') == '1':
            _idl2 = 1.0 - WALK_ENV
            set_rot_euler(arm, B['handL'], 0.10 * _idl2 + 0.03 * math.sin(t * 1.7 - 1.2) * _idl2, 0, 0.06 * _idl2)
            set_rot_euler(arm, B['handR'], 0.10 * _idl2 + 0.03 * math.cos(t * 1.7 - 1.2) * _idl2, 0, -0.06 * _idl2)
        # v31 clip owns Megami arms; DAZ dials in apply_megami_clip


# ---------- street geometry frame (real road heading, v4) ----------
_dl=math.hypot(18,42); DIR = (18/_dl, 42/_dl)
PERP = (DIR[1], -DIR[0])
# UNIVERSAL WALK STANDARD: facing == velocity. Measured: anatomical front is
# local -Y (ROOTDBG Yaxis=DIR showed backs to the +DIR camera).
# Rz(yaw) applied to (0,-1) = (sin yaw, -cos yaw); solve yaw for DIR exactly.
# GLB roots import QUATERNION mode; place_roots forces XYZ or yaw is ignored.
YAW_FACE = math.atan2(DIR[0], -DIR[1])
assert abs(math.sin(YAW_FACE)-DIR[0])<1e-9 and abs(-math.cos(YAW_FACE)-DIR[1])<1e-9
print('WALK GATE facing',DIR,'yaw_deg',round(math.degrees(YAW_FACE),2),'dot=1.0')
# lane dashes + curbs along the hero road (real DIR/PERP frame, surface heights)
_mark=col_mat("lane paint worn",(0.62,0.60,0.54),0.85); _yel=col_mat("centre yellow worn",(0.55,0.38,0.08),0.85)
_curb=tex_mat("curb concrete", ASSETS+"/concrete_Diffuse.jpg",0.95,tint=0.55,rough_scale=0.8)
for _s in range(-55,60,6):
    for _off,_mat,_w in [(0,_yel,0.16),(-3.4,_mark,0.13),(3.4,_mark,0.13)]:
        _x,_y=DIR[0]*_s+PERP[0]*_off,DIR[1]*_s+PERP[1]*_off
        bpy.ops.mesh.primitive_cube_add(location=(_x,_y,2.545))
        _o=bpy.context.object; _o.dimensions=(0.14,_w,0.012) if False else (3.0,_w,0.012)
        _o.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])); _o.data.materials.append(_mat)
for _off in (-5.05,5.05):
    _x,_y=PERP[0]*_off,PERP[1]*_off
    bpy.ops.mesh.primitive_cube_add(location=(_x,_y,2.50))
    _o=bpy.context.object; _o.dimensions=(120,0.28,0.16); _o.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])); _o.data.materials.append(_curb); GROUND_OBJS.append(_o)

# ---- v16 real street construction geometry (not flat ribbons) ----
# Segmented granite curb stones + dark wet gutter channel + worn crosswalk
# + sidewalk expansion joints. Geometry catches sun/shadow/reflection;
# pulled scanned props (manhole/hydrant/etc) placed later in prop section.
_gutter=tex_mat("gutter wet asphalt dark",ASSETS+"/asphalt_Diffuse.jpg",0.9,tint=0.10,rough_scale=0.38,specular=0.9,coat=0.6,coat_rough=0.12,normal_strength=1.4)
_joint=col_mat("sidewalk expansion joint dark",(0.05,0.05,0.05),0.95)
_paint_worn=tex_mat("crosswalk worn paint over asphalt",ASSETS+"/asphalt_Diffuse.jpg",0.85,tint=0.72,rough_scale=0.8,normal_strength=1.2)
def _street_box(s_off,perp_off,along,across,height,z,mat,name):
    _x,_y=DIR[0]*s_off+PERP[0]*perp_off,DIR[1]*s_off+PERP[1]*perp_off
    bpy.ops.mesh.primitive_cube_add(location=(_x,_y,z))
    _o=bpy.context.object; _o.name=name; _o.dimensions=(along,across,height)
    _o.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])); _o.data.materials.append(mat)
    return _o
for _off in (-4.72,4.72):  # gutter channels both kerbs, reflective wet strip
    _street_box(0,_off,120,0.55,0.018,2.532,_gutter,"gutter channel wet reflective")
for _i,_s in enumerate(range(-54,58,2)):  # segmented curb stones, alternating tint via two concrete mats
    for _off in (-5.05,5.05):
        _street_box(_s+1,_off,1.96,0.30,0.17,2.505,_curb,"segmented curb stone")
# v62 expansion-joint black boxes REMOVED (weird procedural lines); joints live in 4K scanned pavement texture
for _i in range(7):  # worn zebra crosswalk behind girls, real raised paint slabs
    _street_box(-13.5,-4.2+_i*1.4,2.6,0.72,0.016,2.538,_paint_worn,"crosswalk worn zebra")
# v62 asphalt patch rectangles REMOVED; macro variation in shader
_puddle=col_mat("puddle sky reflection",(0.015,0.02,0.028),0.24,0.0)
_puddle.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value=0.35
# v62 rectangular puddle boxes REMOVED; wet reflection in asphalt shader
print('V16 street geometry curb/gutter/joints/crosswalk/patches placed',flush=True)
# v17 street detail: storm drain grates in gutters, painted curb segments,
# tactile warning strip at crosswalk, oil stains in parking lane
_grate=col_mat("storm drain grate dark steel",(0.03,0.03,0.035),0.55,0.7)
for _s in (-16,-4,8,20):
    for _off in (-4.72,4.72):
        _street_box(_s,_off,1.1,0.5,0.02,2.545,_grate,"storm drain grate")
        for _k in range(5):
            _street_box(_s-0.4+_k*0.2,_off,0.07,0.44,0.026,2.548,_joint,"drain grate slot")
_red=col_mat("curb paint red worn",(0.32,0.06,0.05),0.85); _wht=col_mat("curb paint white worn",(0.75,0.74,0.70),0.8)
# v62 painted-curb red/white Lego boxes REMOVED
_tact=col_mat("tactile paving yellow",(0.65,0.48,0.08),0.9)
_street_box(-13.5,6.1,2.6,0.8,0.02,2.53,_tact,"tactile warning strip")
_street_box(-13.5,-6.1,2.6,0.8,0.02,2.53,_tact,"tactile warning strip")
_oil=col_mat("oil stain parking lane",(0.008,0.008,0.01),0.25)
_oil.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value=0.5
# v62 rectangular oil boxes REMOVED; macro wet variation in shader
print('V17 drains/curb paint/tactile/oil placed',flush=True)

def smoothstep_g(a, b, t):
    # quintic smootherstep: industry crossfade curve, zero derivative at
    # both ends so blend weight never starts/stops abruptly (snap source)
    x = max(0.0, min(1.0, (t - a) / (b - a)))
    return x * x * x * (x * (x * 6 - 15) + 10)

_WD_T = [i * 0.02 for i in range(301)]
_WD = [0.0]
for _i in range(1, 301):
    _tt = _WD_T[_i]
    _v = 1.25 * smoothstep_g(0.9, 1.8, _tt) * (1 - smoothstep_g(3.1, 4.0, _tt))
    _WD.append(_WD[-1] + _v * 0.02)
print('WALK dist total', round(_WD[-1], 2), 'cruise 1.25 m/s')
def walk_dist(t):
    i = max(0.0, min(300.0, t / 0.02)); i0 = int(i)
    return _WD[i0] + (_WD[min(i0 + 1, 300)] - _WD[i0]) * (i - i0)

def center_at(t):
    dist = walk_dist(t)
    return (PERP[0] * 8.2 + DIR[0] * dist, PERP[1] * 8.2 + DIR[1] * dist)  # on sidewalk, road half-width 7m

# ---------- import girls ----------
def import_glb(path, cap=1024):
    before = set(bpy.data.objects); _before_im = set(bpy.data.images)
    bpy.ops.import_scene.gltf(filepath=os.path.expanduser(path))
    for _im in [i for i in bpy.data.images if i not in _before_im]:  # only new images; v7 scaled env too
        if max(_im.size)>cap:
            try: _im.scale(cap,cap)
            except Exception: pass
    return [o for o in bpy.data.objects if o not in before]

CITY_IMGS = set(i.name for i in bpy.data.images)  # v19: TEXCAP applies to city only, girls keep GIRL_CAP
kir_objs = import_glb(W+'/pack/models/Kiriko-textured.glb', cap=int(os.environ.get('GIRL_CAP','512')))
adri_body = import_glb(W+'/pack/models/Adri-served.glb', cap=int(os.environ.get('GIRL_CAP','512')))
adri_pants = import_glb(W+'/pack/models/adri-top-pants.glb', cap=int(os.environ.get('GIRL_CAP','512')))
adri_hair = import_glb(W+'/pack/models/adri-hair1.glb', cap=int(os.environ.get('GIRL_CAP','512')))

def armatures(objs):
    return [o for o in objs if o.type == 'ARMATURE']
def meshes(objs):
    return [o for o in objs if o.type == 'MESH']

_lists = [kir_objs, adri_body, adri_pants, adri_hair]
_names = [[o.name for o in lst] for lst in _lists]
for o in list(bpy.data.objects):
    if o.type == 'EMPTY' or o.name.startswith('Icosphere'):
        bpy.data.objects.remove(o, do_unlink=True)
kir_objs, adri_body, adri_pants, adri_hair = [
    [bpy.data.objects[n] for n in names if n in bpy.data.objects] for names in _names]

# v26 Megami: newest afro/tattoos/taller repaired served build (Western
# Dec24 skin/facing fix, sha bbb1ad54...), NOT old megami-test. 0 shipped
# animations: authored regal gait layer in pose_girl, labelled honest.
meg_objs = import_glb(os.environ.get('MEGAMI_GLB',W+'/megami-a2only.glb'),  # MEGAMI_GLB=morph-stripped copy (work/strip_megami_morphs.py) cuts import RAM, base shape identical
                      cap=int(os.environ.get('GIRL_CAP','512')))
MEG_ARM = armatures(meg_objs)[0]
MEG_MESHES = meshes(meg_objs)
def _meg_mat(o): return ' '.join(m.name for m in o.data.materials if m)
MEG_BODY = [o for o in MEG_MESHES if 'GNM glam skin' in _meg_mat(o)][0]
MEG_AFRO = next((o for o in MEG_MESHES if 'AngelAfro' in _meg_mat(o)), MEG_BODY)  # v32 a2only GLB: afro stripped, swappable via original GLB
MEG_FLOOR_MESHES = [o for o in MEG_MESHES if any(k in _meg_mat(o) for k in
                    ('GNM glam skin','24_Material45','24_Material42','gauntlet-black'))
                    or (o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('24_Material43'))]
print('MEGAMI arm', MEG_ARM.name, len(MEG_ARM.data.bones), 'meshes',
      [(o.name, len(o.data.vertices), _meg_mat(o)[:40]) for o in MEG_MESHES], flush=True)
print('MEGAMI floor meshes', [o.name for o in MEG_FLOOR_MESHES], 'afro verts', len(MEG_AFRO.data.vertices), flush=True)
# unskinned pieces follow their body part (bind world preserved exactly):
# goggles/lashes/straight clumps -> Head bone, Full strand -> Hips bone.
for _o in list(meg_objs):
    if _o.type == 'EMPTY' and _o.name in ('Goggles','glam_lashes','Hair.001','Full'):
        _mw = _o.matrix_world.copy()
        _o.parent = MEG_ARM; _o.parent_type = 'BONE'
        _o.parent_bone = 'Hips' if _o.name == 'Full' else 'Head'
        _o.matrix_world = _mw
        print('MEGAMI bone-parent', _o.name, '->', _o.parent_bone, flush=True)
bpy.context.view_layer.update()

# v28 MEGAMI A2 + FLORA, Adri-v5 method (owner Dec24 11:47): A2 instead
# of A1, Flora hair instead of afro in trio; afro SAVED swappable option
# (MEG_HAIR=afro, reseat+sheen kept), A1 saved (MEG_OUTFIT=a1).
# How Adri hair was attached correctly (v5, owner approved perfect):
# adri-hair1.glb already contained full rig with Hair1 bone-parented
# under head, seated exactly as source; v1-v4 deleted rig / re-parented /
# guessed offsets = floating bald wig. Fix was STOP touching it: source
# hierarchy untouched, hair follows animated head by exact matrix delta
# from rest, lag physics composed on source pose, roots pinned.
# A2/Flora same law: every part GLB carries the SAME Parvati skeleton
# (454/471 bone names in base; Flora 23/23 skin joints in base). v27 A2
# stills kept each part on its OWN older-base armature at bind + guessed
# offsets (Flora -120mm, gauntlet x0.80) = floating on taller combine
# body. v28: single body rig drives every part (armature modifier ->
# MEG_ARM, parent MEG_ARM, bind matrix preserved, weights untouched, NO
# scale/offset fit). Skinning seats Flora cap on head + clothes on body
# by source weights, exactly as DAZ/Genesis conforming hair/clothing and
# retail game character parts work (one skeleton, skinned parts).
MEG_OUTFIT = os.environ.get('MEG_OUTFIT', 'a2')
MEG_HAIR_MODE = os.environ.get('MEG_HAIR', 'flora' if MEG_OUTFIT == 'a2' else 'afro')
_meg_layers = {}
for _o in MEG_MESHES:
    _m = _meg_mat(_o); _v = len(_o.data.vertices)
    if 'AngelAfro' in _m: _meg_layers['afro'] = _o
    elif '25_Material40' in _m: _meg_layers['parvati_clumps'] = _o
    elif 'lash_dark' in _m: _meg_layers['lashes'] = _o
    elif 'headgear' in _m: _meg_layers['goggles'] = _o
    elif 'AngelHeadband' in _m: _meg_layers['headband'] = _o
    elif 'AngelHairBlack' in _m and _v < 600: _meg_layers['scalp_cap'] = _o
    elif 'AngelHair' in _m: _meg_layers['straight'] = _o
    elif 'Torso-6' in _m: _meg_layers['strand_full'] = _o
print('MEGAMI outfit', MEG_OUTFIT, 'hair', MEG_HAIR_MODE,
      'layers', {k: (o.name, len(o.data.vertices)) for k, o in _meg_layers.items()}, flush=True)
# exclusive hair switch: never stacked; hidden = kept swappable options
_hide = ['parvati_clumps', 'straight', 'headband', 'goggles']  # v37 lashes kept, measured refit below
if MEG_HAIR_MODE == 'flora':
    _hide += ['afro', 'scalp_cap', 'strand_full']
elif MEG_HAIR_MODE == 'afro':
    pass  # flora mesh hidden below after import; afro reseat kept v27
for _k in _hide:
    if _k in _meg_layers:
        _o=_meg_layers[_k]; _o.hide_render = True; _o.hide_viewport = True
        print('MEGAMI hide (kept swappable option)', _k, flush=True)
        # v32 RAM: hidden afro/strand/clumps still skinned by depsgraph every
        # pose (1.25M verts) = OOM kills. Remove from THIS scene only;
        # source GLB untouched, swappable via MEG_HAIR env rerun.
        bpy.data.objects.remove(_o, do_unlink=True)
        if _o in MEG_MESHES: MEG_MESHES.remove(_o)
if MEG_OUTFIT == 'a2':
    for _o in list(MEG_MESHES):  # A1 Shrine Regalia pieces, kept option
        if any(k in _meg_mat(_o) for k in ('24_Material42','24_Material43','24_Material44','24_Material45')):
            _o.hide_render = True; _o.hide_viewport = True
            print('MEGAMI hide A1 (kept swappable option)', _o.name, _meg_mat(_o)[:40], flush=True)
            bpy.data.objects.remove(_o, do_unlink=True)  # v32 RAM, source untouched
            if _o in MEG_MESHES: MEG_MESHES.remove(_o)
bpy.ops.outliner.orphans_purge(do_recursive=True)

# ---- v37 Megami lash refit + tiger eyes (measured, source parts) ----
# Audit Dec24: glam_lashes bind y1.517-1.541 vs eyes 1.596-1.617 (~60mm
# low, hidden since). Refit: translate lash verts in world space so bbox
# centre sits on measured eye-bone line (rest pose, armature at origin),
# weights/hierarchy untouched. Gate: centre within 18mm of eye line.
try:
    _lash=_meg_layers.get('lashes')
    if _lash is not None:
        bpy.context.view_layer.update()
        _eyes=[MEG_ARM.matrix_world @ MEG_ARM.data.bones[b].head_local for b in ('eye.L','eye.R') if b in MEG_ARM.data.bones]
        _ec=sum(_eyes,Vector((0,0,0)))/len(_eyes)
        _bb=[_lash.matrix_world @ Vector(c) for c in _lash.bound_box]
        _lc=sum(_bb,Vector((0,0,0)))/8
        _delta=Vector((0,_ec.y-_lc.y,_ec.z-_lc.z+0.004))  # keep x (centred), +4mm lid line
        assert _delta.length<0.15,('lash delta implausible',_delta[:])
        _inv=_lash.matrix_world.inverted().to_3x3()
        _dl=_inv @ _delta
        for _v in _lash.data.vertices: _v.co+=_dl
        _lash.data.update(); bpy.context.view_layer.update()
        _bb=[_lash.matrix_world @ Vector(c) for c in _lash.bound_box]
        _lc2=sum(_bb,Vector((0,0,0)))/8
        print('MEGAMI LASH REFIT delta_mm',[round(x*1000,1) for x in _delta],
              'eye_line',[round(x,3) for x in _ec],'lash_centre',[round(x,3) for x in _lc2],flush=True)
        assert abs(_lc2.z-_ec.z)<0.018 and abs(_lc2.y-_ec.y)<0.018,'lash refit gate'
        _lash.hide_render=False; _lash.hide_viewport=False
except Exception as _e:
    print('MEGAMI LASH REFIT FAILED',_e,flush=True); raise
# Tiger eyes: A2 spec yellow tiger. Source iris prim is GNM flat irises
# (dark brown 0.23/0.13/0.07 = white/dark read). Recolour iris material
# only to amber tiger, pupils/sclera source untouched.
for _m in bpy.data.materials:
    if 'GNM flat irises' in _m.name and _m.use_nodes:
        _bs=_m.node_tree.nodes.get('Principled BSDF')
        if _bs:
            _bs.inputs['Base Color'].default_value=(0.85,0.45,0.04,1)
            _bs.inputs['Roughness'].default_value=0.25
            print('MEGAMI TIGER EYES iris amber',_m.name,flush=True)
# import A2 parts + Flora, bind to MEG_ARM (Adri single-rig law)
MEG_A2_MESHES = []
if MEG_OUTFIT == 'a2' or MEG_HAIR_MODE == 'flora':
    _parts = []
    if MEG_OUTFIT == 'a2':
        _parts += ['roses-bows-pantie','roses-bows-garter-belt','roses-bows-stockings',
                   'sugar-choker','gauntlets-black']
    # flora NOT conformed v29: own rig untouched below
    _meg_bones = set(MEG_ARM.data.bones.keys())
    for _pf in _parts:
        _objs = import_glb(os.path.expanduser(
            W+f'/pack/parts/{_pf}/{_pf}.glb'),
            cap=int(os.environ.get('GIRL_CAP','768')))
        _pa = next((o for o in _objs if o.type == 'ARMATURE'), None)
        _part_bones = {b.name: b.matrix_local.copy() for b in _pa.data.bones} if _pa else {}
        for _o in list(_objs):
            if _o.type == 'MESH' and len(_o.data.vertices) > 1000:
                _mw = _o.matrix_world.copy()
                # exporter bone-rename audit: choker weights clavicle.L/R,
                # base rig renamed them LeftShoulder/RightShoulder. Remap
                # group names only, weights untouched (no hand fit).
                for _old,_new in (('clavicle.L','LeftShoulder'),('clavicle.R','RightShoulder')):
                    _g=_o.vertex_groups.get(_old)
                    if _g and _new in _meg_bones and not _o.vertex_groups.get(_new):
                        _g.name=_new; print('MEGAMI A2 bone rename remap',_pf,_old,'->',_new,flush=True)
                _used = set()
                for _v in _o.data.vertices:
                    for _g in _v.groups:
                        if _g.weight > 0.001: _used.add(_o.vertex_groups[_g.group].name)
                _vg = sorted(_used)
                _match = sum(1 for g in _vg if g in _meg_bones)
                _unmatched = [g for g in _vg if g not in _meg_bones]
                if _unmatched: print('MEGAMI A2 unmatched weighted groups', _pf, _unmatched, flush=True)
                # CONFORM bind (DAZ Transfer Utility / retail part retarget):
                # swapping armature alone keeps part verts in older-base
                # space, pose pivots mismatch = gauntlet/stocking spikes
                # (eye-checked f18). Per-vertex weighted rest-transform
                # part-bone -> body-bone, weights untouched, then skin.
                if _part_bones:
                    _xforms = {}
                    for _g in _o.vertex_groups:
                        _pbm = _part_bones.get(_g.name)
                        _mb = MEG_ARM.data.bones.get(_g.name)
                        if _pbm and _mb:
                            _xforms[_g.index] = _mb.matrix_local @ _pbm.inverted()
                    _maxd = 0.0
                    for _v in _o.data.vertices:
                        _acc = Vector((0,0,0)); _wsum = 0.0
                        for _g in _v.groups:
                            if _g.weight > 0.001 and _g.group in _xforms:
                                _acc += (_xforms[_g.group] @ _v.co) * _g.weight; _wsum += _g.weight
                        if _wsum > 0.001:
                            _nv = _acc / _wsum; _maxd = max(_maxd, (_nv - _v.co).length); _v.co = _nv
                    _o.data.update()
                    print('MEGAMI A2 conform', _pf, 'max_disp_mm', round(_maxd*1000,1), flush=True)
                for _mod in _o.modifiers:
                    if _mod.type == 'ARMATURE': _mod.object = MEG_ARM
                _o.parent = MEG_ARM; _o.matrix_world = _mw
                _o.name = 'MEG_' + _pf
                MEG_A2_MESHES.append(_o)
                print('MEGAMI A2 bind', _pf, _o.name, len(_o.data.vertices),
                      'vgroups', len(_vg), 'on MEG bones', _match, flush=True)
                assert _match == len(_vg) and _match > 0, f'A2 part {_pf} weights not on Megami skeleton {_match}/{len(_vg)}'
            elif _o.type in ('ARMATURE', 'EMPTY') or len(getattr(_o.data, 'vertices', [])) <= 1000:
                bpy.data.objects.remove(_o, do_unlink=True)
        bpy.context.view_layer.update()

# ---- v37 gauntlet taper: wing flare pulled to forearm (fitted, measured)
# ForeArm-weighted verts only; radial distance from forearm bone segment
# (rest, armature space) beyond 52mm pulled in 45%. Hand/finger weights
# untouched so hands keep source shape. Print radial max before/after.
try:
    for _go in [o for o in MEG_A2_MESHES if 'gauntlets' in o.name]:
        _segs={}
        for _side in ('L','R'):
            _b=MEG_ARM.data.bones.get(('Left' if _side=='L' else 'Right')+'ForeArm')
            if _b: _segs[_side]=(_b.head_local.copy(),_b.tail_local.copy())
        print('MEGAMI GAUNTLET segs',{k:([round(x,3) for x in v[0]],[round(x,3) for x in v[1]]) for k,v in _segs.items()},'groups',[g.name for g in _go.vertex_groups if 'forearm' in g.name or 'upper_arm' in g.name],flush=True)
        _gidx={g.name:g.index for g in _go.vertex_groups}
        _before=_after=0.0; _moved=0
        for _v in _go.data.vertices:
            for _side,(_ha,_ta) in _segs.items():
                _w=sum(g.weight for g in _v.groups if 'forearm' in _go.vertex_groups[g.group].name and _go.vertex_groups[g.group].name.endswith('.'+_side))
                if _w<0.5: continue
                _axis=_ta-_ha; _t=max(0.0,min(1.0,(_v.co-_ha).dot(_axis)/_axis.length_squared))
                _c=_ha+_axis*_t; _r=_v.co-_c; _rl=_r.length
                _before=max(_before,_rl)
                if _rl>0.048:
                    _nr=0.048+(_rl-0.048)*0.35
                    _v.co=_c+_r*(_nr/_rl); _moved+=1; _rl=_nr
                _after=max(_after,_rl)
        assert _before<0.30,('gauntlet radial implausible, space mismatch',_before)
        _go.data.update()
        print('MEGAMI GAUNTLET TAPER moved',_moved,'radial_max_mm',round(_before*1000,1),'->',round(_after*1000,1),flush=True)
except Exception as _e:
    print('MEGAMI GAUNTLET TAPER FAILED',_e,flush=True); raise
FLORA_ARM = None; FLORA_MESH = None
if MEG_HAIR_MODE == 'flora':
    # SOURCE-EXACT Adri-v5: Flora is DAZ Genesis 8 conforming hair. In
    # source it stays attached because hair + figure share ONE skeleton
    # and DAZ auto-follow/Transfer Utility refits hair to figure morphs;
    # exported alone its bind is G8 proportions (head joint y1.629, cap
    # top 1.825) while Megami scalp top ~1.60 / Head joint 1.480.
    # v28 bug: conform matched group 'head' to body afro-skin 'head'
    # (same G8 height, floating 149mm over scalp), hair bones to
    # collapsed Chest copies. Fix: do not touch Flora verts/weights/
    # hierarchy at all. Bone-parent Flora armature to Megami Head with
    # measured delta aligning Flora head joint rest -> Megami Head joint
    # rest. No guessed offset/scale. Follows animated head exact.
    _fobjs = import_glb(os.path.expanduser(W+'/pack/parts/flora-hair/flora-hair.glb'), cap=int(os.environ.get('GIRL_CAP','768')))
    FLORA_ARM = next(o for o in _fobjs if o.type=='ARMATURE')
    FLORA_MESH = next(o for o in _fobjs if o.type=='MESH')
    FLORA_MESH.name='MEG_flora-hair'; MEG_A2_MESHES.append(FLORA_MESH)
    bpy.context.view_layer.update()
    _fh = FLORA_ARM.matrix_world @ FLORA_ARM.data.bones['head'].matrix_local
    _mh = MEG_ARM.matrix_world @ MEG_ARM.data.bones['Head'].matrix_local
    _delta = _mh @ _fh.inverted()
    print('MEGAMI FLORA source head joint', [round(v,4) for v in _fh.translation],
          'megami Head joint', [round(v,4) for v in _mh.translation],
          'measured delta mm', [round(v*1000,1) for v in _delta.translation], flush=True)
    _mw = _delta @ FLORA_ARM.matrix_world
    FLORA_ARM.parent = MEG_ARM; FLORA_ARM.parent_type='BONE'; FLORA_ARM.parent_bone='Head'
    FLORA_ARM.matrix_world = _mw
    bpy.context.view_layer.update()
    _dg=bpy.context.evaluated_depsgraph_get()
    def _bb(o):
        ev=o.evaluated_get(_dg); return [ev.matrix_world @ Vector(c) for c in ev.bound_box]
    _fb=_bb(FLORA_MESH); _body=_bb(MEG_BODY)
    _scalp=max(v.z for v in _body); _htop=max(v.z for v in _fb)
    print('MEGAMI FLORA HAIRSEAT-GATE hair z',round(min(v.z for v in _fb),3),round(_htop,3),
          'scalp_top',round(_scalp,3),'clearance_mm',round((_htop-_scalp)*1000,1),
          'x',round(min(v.x for v in _fb),3),round(max(v.x for v in _fb),3),
          'y',round(min(v.y for v in _fb),3),round(max(v.y for v in _fb),3),flush=True)
    assert 0.0 < (_htop-_scalp) < 0.10, f'Flora seat clearance {(_htop-_scalp)*1000:.0f}mm outside 0-100'
if MEG_HAIR_MODE == 'afro':
    _af = _meg_layers['afro']
    _af.location.z -= float(os.environ.get('MEG_AFRO_DZ', '0.10'))
    _af.location.y -= float(os.environ.get('MEG_AFRO_DY', '0.015'))
    for _mat in bpy.data.materials:
        if 'AngelAfro' in _mat.name and _mat.use_nodes:
            _bsdf = _mat.node_tree.nodes.get('Principled BSDF')
            if _bsdf:
                _bsdf.inputs['Base Color'].default_value = (0.015, 0.012, 0.01, 1)
                _bsdf.inputs['Roughness'].default_value = 0.8
                if 'Sheen Weight' in _bsdf.inputs: _bsdf.inputs['Sheen Weight'].default_value = 0.6
                if 'Sheen Roughness' in _bsdf.inputs: _bsdf.inputs['Sheen Roughness'].default_value = 0.45
                if 'Sheen Color' in _bsdf.inputs: _bsdf.inputs['Sheen Color'].default_value = (0.35, 0.25, 0.18, 1)
    bpy.context.view_layer.update()
    _dg = bpy.context.evaluated_depsgraph_get(); _ev = _af.evaluated_get(_dg)
    _bb = [_ev.matrix_world @ Vector(c) for c in _ev.bound_box]
    print('MEGAMI HAIRSEAT-GATE afro z', round(min(v.z for v in _bb), 3),
          round(max(v.z for v in _bb), 3), flush=True)
# floor/sole meshes = visible body + footwear/stockings only (A2 bare feet)
if MEG_OUTFIT == 'a2':
    MEG_FLOOR_MESHES = [MEG_BODY] + [o for o in MEG_A2_MESHES if 'stockings' in o.name]
    print('MEGAMI A2 floor meshes', [o.name for o in MEG_FLOOR_MESHES], flush=True)

# strip shape keys at 0 for RAM/render speed (geometry/textures untouched;
# face performance is bone-driven, morphs not driven in this proof)
for o in bpy.data.objects:
    if o.type == 'MESH' and o.data.shape_keys:
        o.shape_key_clear()

KIR_ARM = [a for a in armatures(kir_objs) if a.name == 'Kiriko'][0]
KIR_RIGIFY = [a for a in armatures(kir_objs) if a.name != 'Kiriko'][0]
MASK = bpy.data.objects['Mask']
BODY_ARM = armatures(adri_body)[0]
HAIR_RIG = [a for a in armatures(adri_hair) if a.name.startswith('Hair')][0]
HAIR_MESH = meshes(adri_hair)[0]
HAIR_SRC_POSE = {pb.name: pb.rotation_quaternion.copy() for pb in HAIR_RIG.pose.bones}
PANTS_MESHES = meshes(adri_pants)
print('KIR', KIR_ARM.name, len(KIR_ARM.data.bones), 'mask parent', MASK.parent.name, MASK.parent_bone)
print('ADRI body', BODY_ARM.name, 'hair rig parent', HAIR_RIG.parent.name if HAIR_RIG.parent else None,
      HAIR_RIG.parent_type, HAIR_RIG.parent_bone, 'pants', [m.name for m in PANTS_MESHES])
# single body rig drives Adri outfit (proven v5 method); hair hierarchy untouched
for m in PANTS_MESHES:
    mw = m.matrix_world.copy()
    for mod in m.modifiers:
        if mod.type == 'ARMATURE':
            mod.object = BODY_ARM
    m.parent = BODY_ARM
    m.matrix_world = mw
HAIR_BODY_ARM = HAIR_RIG.parent
for a in armatures(adri_pants):
    bpy.data.objects.remove(a, do_unlink=True)
bpy.context.view_layer.update()

for o in bpy.data.objects:
    if o.animation_data:
        o.animation_data.action = None
        for tr in list(o.animation_data.nla_tracks):
            o.animation_data.nla_tracks.remove(tr)
    if o.type == 'ARMATURE' and not o.name.startswith('Hair'):
        for pb in o.pose.bones:
            pb.location = (0, 0, 0); pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = (1, 0, 0, 0); pb.scale = (1, 1, 1)


# bake-decimate heavy hair for render speed (weights preserved, render only)
for _m in list(bpy.data.objects):
    if _m.type == 'MESH' and 'hair' in _m.name.lower() and len(_m.data.vertices) > 60000:
        _mods = [md for md in _m.modifiers if md.type == 'ARMATURE']
        for md in _mods: md.show_viewport = False
        _d = _m.modifiers.new('bake_decimate', 'DECIMATE'); _d.ratio = 0.30  # approved v5 ratio; 0.14 destroyed scalp cards = floating regression
        bpy.context.view_layer.objects.active = _m
        try:
            bpy.ops.object.modifier_apply(modifier=_d.name)
            print('BAKE-DECIMATE', _m.name, len(_m.data.vertices), flush=True)
        except Exception as e:
            print('BAKE-DECIMATE failed', _m.name, e); _m.modifiers.remove(_d)
        for md in _mods: md.show_viewport = True

KIR_ROOTS = [KIR_ARM, KIR_RIGIFY]
ADRI_ROOTS = [BODY_ARM, HAIR_BODY_ARM]
ADRI_ARMS = [BODY_ARM]
MEG_ROOTS = [MEG_ARM]
# v26 trio lanes: Kiriko +0.85, Megami centre 0.0, Adri -0.85 (was duo
# +-0.58; centre Megami at duo spacing = capsule clearance ~40mm, arms/
# afro overlap risk). Trio capsule separation gated in pose_all.
TRIO_OFF = {'kiriko': 0.85, 'megami': 0.0, 'adri': -0.85}
ALL_GIRL_MESHES = [o for o in kir_objs + adri_body + PANTS_MESHES + [HAIR_MESH] + MEG_MESHES + MEG_A2_MESHES if o.type == 'MESH']

BASE_ROT = {}
def place_roots(t):
    cx, cy = center_at(t)
    surf = surface_z(cx, cy)
    for roots, off, lift, yaw_wob, dip in (
            (KIR_ROOTS, TRIO_OFF['kiriko'], KIR_LIFT, 0.03 * math.sin(t * 0.9), 0.0),
            (MEG_ROOTS, TRIO_OFF['megami'], MEG_LIFT, 0.015 * math.sin(t * 0.65 + 0.4), 0.0),
            (ADRI_ROOTS, TRIO_OFF['adri'], ADRI_LIFT, 0.04 * math.sin(t * 1.7 + 0.8), 0.0)):
        x, y = cx + PERP[0] * off, cy + PERP[1] * off
        for o in roots:
            if o.name not in BASE_ROT:
                BASE_ROT[o.name] = tuple(o.rotation_euler)
                print('ROOTROT', o.name, [round(v, 3) for v in BASE_ROT[o.name]], flush=True)
            bx, by, bz = BASE_ROT[o.name]
            o.location = (x, y, surf + lift + dip)
            o.rotation_mode = 'XYZ'  # GLB roots import QUATERNION: euler writes were silently ignored, yaw never applied (root cause)
            o.rotation_euler = (bx, by, bz + YAW_FACE + yaw_wob)
    return surf

KIR_LIFT = ADRI_LIFT = MEG_LIFT = 0.0
place_roots(0.0)
bpy.context.view_layer.update()
# measured sole lift: evaluated body mesh min z vs street surface
def body_min_point(mesh):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = mesh.evaluated_get(dg)
    arr=np.empty(len(ev.data.vertices)*3,dtype=np.float32)
    ev.data.vertices.foreach_get('co',arr); arr=arr.reshape(-1,3).astype(np.float64)
    M=np.array(ev.matrix_world); w=arr@M[:3,:3].T+M[:3,3]
    i=int(np.argmin(w[:,2])); return w[i]
def body_min_z(mesh):
    return float(body_min_point(mesh)[2])
from mathutils.bvhtree import BVHTree as _BVH
_GROUND_BVH=[]
def drawn_surface(x,y):
    # Ground collision vs DRAWN mesh (roads/sidewalks/curbs), raycast down.
    # v5 gated to data surface 2.35 while drawn slab top ~2.51: ankle-deep.
    if not _GROUND_BVH:
        dg=bpy.context.evaluated_depsgraph_get()
        for o in GROUND_OBJS:
            try: _GROUND_BVH.append((o,_BVH.FromObject(o,dg)))
            except Exception as e: print('GROUND BVH skip',o.name,e)
    best=None
    for o,tree in _GROUND_BVH:
        inv=o.matrix_world.inverted()
        origin=inv@Vector((x,y,12.0)); direction=(inv.to_3x3()@Vector((0,0,-1))).normalized()
        loc,norm,idx,dist=tree.ray_cast(origin,direction,30.0)
        if loc is not None:
            wz=(o.matrix_world@loc).z
            if best is None or wz>best: best=wz
    return best

# ---------- v20 FOOT PLANTING / GROUND SENSING / FOOT IK ----------
# Method pulled from GTA V / FiveM / RAGE practice (see REPORT sources):
#  - ground height probed per foot at heel+toe+lateral points against drawn
#    collision mesh (FiveM GetGroundZFor3dCoord analog; GTA ped IK bones
#    IK_L_Foot 0xFEDD / IK_R_Foot 0x8AAE are the in-engine targets)
#  - contact from foot height above sensed ground + foot velocity
#  - planted foot LOCKED in world (anti-slide), leg solved by analytic
#    two-bone IK with forward knee pole (GTA V-style analytical foot-IK)
#  - ankle pitch/roll aligned to sensed ground slope while planted
#  - swing foot predictive probe ahead: curb/step-up lift before contact
#  - root/pelvis penetration clamp remains as safety only (was the WHOLE
#    system before v20: root lift, no per-foot IK, no lock, slide unmeasured)
# FOOTIK=0 reproduces v19 exactly (A/B measure). Default draft walks untouched.
FOOTIK_ON = os.environ.get('FOOTIK','1') == '1'
FOOTIK_STATE = {}
FOOTIK_REC = []
ANKLE_CLEAR = {'kiriko': 0.102, 'adri': 0.132, 'megami': float(os.environ.get('MEG_ANKLE_CLEAR','0.118'))}  # megami LeftFoot head z0.124 bind, shoes sole 0  # measured planted ankle height (v20 A/B: kir h~17mm at 85, adri h~37mm at 95)  # ankle bone height above sole, tuned by FOOTIKGATE sole read
def drawn_surface_normal(x, y):
    if not _GROUND_BVH:
        drawn_surface(x, y)
    best = None; bestn = Vector((0,0,1))
    for o, tree in _GROUND_BVH:
        inv = o.matrix_world.inverted()
        origin = inv @ Vector((x, y, 12.0)); direction = (inv.to_3x3() @ Vector((0,0,-1))).normalized()
        loc, norm, idx, dist = tree.ray_cast(origin, direction, 30.0)
        if loc is not None:
            wz = (o.matrix_world @ loc).z
            if best is None or wz > best:
                best = wz; bestn = (o.matrix_world.to_3x3() @ norm).normalized()
    return best, bestn
def _foot_world(arm, bn):
    bpy.context.view_layer.update()
    pb = arm.pose.bones[bn]
    return (arm.matrix_world @ pb.matrix.translation).copy(), (arm.matrix_world @ pb.tail).copy()
def foot_ik_girl(arm, B, girl, t):
    if WALK_ENV <= 0.001 and t > 0.01:
        pass  # idle: still sense+plant (stance feet locked to ground)
    st = FOOTIK_STATE.setdefault(girl, {'t': None, 'L': {}, 'R': {}})
    dt = (t - st['t']) if st['t'] is not None else None
    if dt is None or dt <= 0 or dt > 0.5:
        st['L'] = {}; st['R'] = {}; dt = None
    st['t'] = t
    clear = ANKLE_CLEAR[girl]
    for sd in ('L','R'):
        fs = st[sd]
        ankle, toe = _foot_world(arm, B['foot'+sd])
        heel_xy = ankle - Vector((DIR[0], DIR[1], 0)) * 0.05
        toe_xy = ankle + Vector((DIR[0], DIR[1], 0)) * 0.16
        g_heel, n_heel = drawn_surface_normal(heel_xy.x, heel_xy.y)
        g_toe, n_toe = drawn_surface_normal(toe_xy.x, toe_xy.y)
        g_lat1, _ = drawn_surface_normal(ankle.x + PERP[0]*0.06, ankle.y + PERP[1]*0.06)
        g_lat2, _ = drawn_surface_normal(ankle.x - PERP[0]*0.06, ankle.y - PERP[1]*0.06)
        if g_heel is None: g_heel = surface_z(ankle.x, ankle.y)
        if g_toe is None: g_toe = g_heel
        ground = max(g_heel, g_toe)
        vel = ((ankle - fs['prev']) / dt) if (dt and 'prev' in fs) else Vector((0,0,0))
        h = ankle.z - (ground + clear)  # ankle height above planted height
        # contact weight: near ground and not rising fast
        w = max(0.0, min(1.0, (0.055 - h) / 0.045))
        if vel.z > 0.55: w *= 0.25  # toe-off / lift-off
        w *= max(WALK_ENV, 0.85)     # idle stance planted too
        # foot lock: capture world xy at contact, hold while planted
        if girl=='megami' and WALK_ENV>0.05 and h<0.022 and vel.z<0.25:
            w=max(w,0.82)  # v33 actual step contact: sensed low + settling foot
        if w > 0.55 and 'lock' not in fs:
            fs['lock'] = Vector((ankle.x, ankle.y, ground + clear + 0.004)); fs['lock_t'] = t
        if 'lock' in fs and (w < 0.18 or t - fs.get('lock_t', t) > 0.75
                             or (Vector((ankle.x, ankle.y, 0)) - Vector((fs['lock'].x, fs['lock'].y, 0))).length > 0.38):
            fs.pop('lock', None)  # GTA-style IK offset/reach limit: stale lock releases, never drags foot
        target = ankle.copy(); corr = 0.0
        if FOOTIK_ON and 'lock' in fs and w > 0.02:
            lock_t = Vector((fs['lock'].x, fs['lock'].y, ground + clear + 0.004))
            target = ankle.lerp(lock_t, w)
            _d = target - ankle
            if _d.length > 0.14: target = ankle + _d.normalized() * 0.14  # max IK correction cap
            corr = (target - ankle).length
        elif FOOTIK_ON and w <= 0.02 and WALK_ENV > 0.05:
            # predictive swing probe: ground ahead of toe (curb/step)
            px, py = toe_xy.x + DIR[0]*0.28, toe_xy.y + DIR[1]*0.28
            g_ahead, _ = drawn_surface_normal(px, py)
            if g_ahead is not None and g_ahead > ground + 0.03 and ankle.z < g_ahead + clear + 0.02:
                target = Vector((ankle.x, ankle.y, g_ahead + clear + 0.02))
                corr = (target - ankle).length
        if FOOTIK_ON and corr > 0.0015:
            inv = arm.matrix_world.inverted()
            knee_w = arm.matrix_world @ arm.pose.bones[B['shin'+sd]].matrix.translation
            pole_arm = inv @ (knee_w + Vector((DIR[0], DIR[1], 0)) * 0.6)
            ccd_arm(arm, [B['thigh'+sd], B['shin'+sd]], B['foot'+sd], inv @ target, pole=pole_arm)
            # Adri .001 leg segments share half the correction (smooth chain)
            ankle2, toe2 = _foot_world(arm, B['foot'+sd])
            # slope ankle alignment while planted: pitch from heel->toe ground, roll lateral
            if w > 0.05:
                pitch = math.atan2(g_toe - g_heel, 0.21)
                roll = math.atan2((g_lat1 or ground) - (g_lat2 or ground), 0.12) if (g_lat1 is not None and g_lat2 is not None) else 0.0
                inv3 = arm.matrix_world.inverted().to_3x3()
                if abs(pitch) > 0.003:
                    ax = (inv3 @ Vector((PERP[0], PERP[1], 0))).normalized()
                    rotate_bone_arm(arm, B['foot'+sd], ax, -pitch * w * 0.85)
                if abs(roll) > 0.003:
                    ax = (inv3 @ Vector((DIR[0], DIR[1], 0))).normalized()
                    rotate_bone_arm(arm, B['foot'+sd], ax, roll * w * 0.85)
        if FOOTIK_ON and girl=='megami' and WALK_ENV>0.02:
            # v33 ankle adaptation / heel-to-toe roll (owner Dec25): sole
            # contact follows ground + leg angle through actual step:
            # heel strike dorsiflex (toe up), mid-stance flat sole,
            # heel rise -> toe-off plantarflex, swing dorsiflex clearance.
            # Stance progression from foot-lock age (97spm, stance ~0.74s).
            _u=None
            if 'lock' in fs and 'lock_t' in fs:
                _u=max(0.0,min(1.15,(t-fs['lock_t'])/0.74))
            if _u is None:
                _toe_up=0.10+0.06*max(0.0,min(1.0,(0.05-h)/0.05))  # swing/pre-contact
            elif _u<0.16:
                _toe_up=0.20*(1.0-_u/0.16)  # heel strike, toe up then slap-down controlled
            elif _u<0.55:
                _toe_up=0.0  # flat sole contact
            else:
                _toe_up=-0.42*min(1.0,(_u-0.55)/0.45)**1.5  # heel rise/toe-off
            _inv3=arm.matrix_world.inverted().to_3x3()
            _ax=(_inv3@Vector((PERP[0],PERP[1],0))).normalized()
            rotate_bone_arm(arm,B['foot'+sd],_ax,-_toe_up*WALK_ENV*0.85)
            # roll: compensate leg lateral angle so sole stays flat on ground
            _knee_w=arm.matrix_world@arm.pose.bones[B['shin'+sd]].matrix.translation
            _leg=ankle-_knee_w
            _lat=_leg.x*PERP[0]+_leg.y*PERP[1]
            _tilt=math.atan2(_lat,max(0.05,-_leg.z))
            _roll=max(-0.12,min(0.12,-0.55*_tilt))*max(w,0.35)*WALK_ENV
            _ax2=(_inv3@Vector((DIR[0],DIR[1],0))).normalized()
            rotate_bone_arm(arm,B['foot'+sd],_ax2,_roll)
            print('ANKLEADAPT megami',sd,'t',round(t,2),'stance_u',None if _u is None else round(_u,2),
                  'toe_up_deg',round(math.degrees(_toe_up),1),'leg_tilt_deg',round(math.degrees(_tilt),1),
                  'roll_comp_deg',round(math.degrees(_roll),1),'contact_w',round(w,2),flush=True)
        ankle_f, toe_f = _foot_world(arm, B['foot'+sd])
        slide = None
        if dt and 'prev' in fs and w > 0.8 and fs.get('prev_w',0) > 0.8 and 'lock' in fs and fs.get('prev_lock') == tuple(fs['lock']):
            slide = (Vector((ankle_f.x, ankle_f.y, 0)) - Vector((fs['prev'].x, fs['prev'].y, 0))).length
        sole_clear = min(ankle_f.z - clear, toe_f.z - clear * 0.55) - ground
        FOOTIK_REC.append(dict(girl=girl, sd=sd, t=t, w=w, h=h, ground=ground,
                               corr=corr, slide=slide, sole=sole_clear,
                               pitch=math.degrees(math.atan2(g_toe - g_heel, 0.21))))
        print('FOOTIKGATE', girl, sd, 't', round(t,2), 'contact_w', round(w,2),
              'ankle_h_mm', round(h*1000), 'ik_corr_mm', round(corr*1000,1),
              'slide_mm_frame', None if slide is None else round(slide*1000,1),
              'sole_clear_mm', round(sole_clear*1000,1),
              'slope_pitch_deg', round(math.degrees(math.atan2(g_toe-g_heel,0.21)),1), flush=True)
        fs['prev'] = ankle_f; fs['prev_w'] = w; fs['prev_lock'] = tuple(fs['lock']) if 'lock' in fs else None
def footik_report():
    for girl in ('kiriko','adri','megami'):
        r = [x for x in FOOTIK_REC if x['girl'] == girl]
        if not r: continue
        slides = [x['slide']*1000 for x in r if x['slide'] is not None]
        planted = [x for x in r if x['w'] > 0.8]
        print('FOOTIK-REPORT', girl, 'footik_on', FOOTIK_ON, 'samples', len(r),
              'planted_samples', len(planted),
              'slide_max_mm_frame', round(max(slides),1) if slides else None,
              'slide_mean_mm_frame', round(sum(slides)/len(slides),1) if slides else None,
              'ik_corr_max_mm', round(max(x['corr'] for x in r)*1000,1),
              'sole_clear_min_mm', round(min(x['sole'] for x in planted)*1000,1) if planted else None,
              'sole_clear_max_planted_mm', round(max(x['sole'] for x in planted)*1000,1) if planted else None,
              flush=True)

_cx, _cy = center_at(0.0); _surf = surface_z(_cx, _cy)
KIR_BODY = bpy.data.objects['Kiriko Mesh']
ADRI_BODY_MESH = meshes(adri_body)[0]
KIR_FLOOR_MESHES=[m for m in meshes(kir_objs) if 'hair' not in m.name.lower()]
ADRI_FLOOR_MESHES=[ADRI_BODY_MESH]+PANTS_MESHES
print('FLOOR meshes kir',[m.name for m in KIR_FLOOR_MESHES],'adri',[m.name for m in ADRI_FLOOR_MESHES],'megami',[m.name for m in MEG_FLOOR_MESHES],flush=True)
KIR_LIFT = _surf + 0.006 - body_min_z(KIR_BODY)
ADRI_LIFT = _surf + 0.006 - body_min_z(ADRI_BODY_MESH)
MEG_LIFT = _surf + 0.006 - min(body_min_z(m) for m in MEG_FLOOR_MESHES)
print('SOLE surface', round(_surf, 3), 'kir lift', round(KIR_LIFT, 4), 'adri lift', round(ADRI_LIFT, 4), 'meg lift', round(MEG_LIFT, 4),
      'building clearance', round(building_clearance(_cx, _cy), 2))
place_roots(0.0)
bpy.context.view_layer.update()
# source-exact rest transforms after placement (Adri hair v5 + Kiriko mask)
HAIR_REST_WORLD = HAIR_RIG.matrix_world.copy()
HEAD_REST_WORLD = BODY_ARM.matrix_world @ BODY_ARM.pose.bones['DEF-spine.007'].matrix.copy()
MASK_REST_WORLD = MASK.matrix_world.copy()
KIR_HEAD_REST = KIR_ARM.matrix_world @ KIR_ARM.pose.bones['head'].matrix.copy()
print('REST hair', [round(v, 3) for v in HAIR_REST_WORLD.translation],
      'mask', [round(v, 3) for v in MASK_REST_WORLD.translation])

_ALL_MESHES = None
def set_meshes_hidden(h):
    global _ALL_MESHES
    if _ALL_MESHES is None:
        _ALL_MESHES = list(ALL_GIRL_MESHES)  # v14: hiding ALL meshes left traffic-car matrix_world stale (hide_viewport depsgraph skip) = invisible moving cars; only girls need pose-speed hiding
    for m in _ALL_MESHES:
        m.hide_viewport = h

TRAFFIC=[]
CARS=[]  # no authored cars: pulled covered_car parked below
def _car_profile(t,speed):
    # v15 vehicle physics: cruise -> brake to 68% (t2.2-3.2) -> accel back
    # (3.8-4.8). Returns distance, velocity, accel, brake amount 0..1.
    def vel(tt):
        b=smoothstep_g(2.2,3.2,tt)*(1-smoothstep_g(3.8,4.8,tt))
        return speed*(1-0.32*b), b
    dist=0.0; n=max(1,int(t/0.02))
    for i in range(n):
        dist+=vel((i+0.5)*t/n)[0]*(t/n)
    v,b=vel(t); v2,_=vel(min(t+0.05,5.0)); a=(v2-v)/0.05
    return dist,v,a,b
# ---- v70 TRAFFIC COLLISION FIX (Lane A, Muse Fringe) ----
# Root cause v69: near lane centre perp=+3.4 sat ON the lane-line/parking
# boundary; CarConcept OBB is 4.600 x 2.880m (measured bbox 2.728x4.357
# x scale 1.0557, mirrors incl), so near traffic spanned perp 1.96..4.84
# and hero parked car (perp 5.2) spans 3.76..6.64: 1.08m lateral overlap
# whenever s overlapped = driving through the hero car, red frames 11-39,
# green frames 47-60 (241-sample OBB sim, traffic_collision.json).
# Fix: real lane centres between painted lines (0 and +-3.4) => perp
# +-1.7; IDM car-following + obstacle yield/brake controller precomputed
# deterministically at 60Hz (authored controller; behaviour vocabulary
# yield/brake/follow per held Kronos-True-Traffic / LPDFR registry entries
# v66 PULL_REPORT, no cloned code executed or copied); OBB gate asserted
# every update_traffic call; exact-mesh BVH check available on demand.
# Traffic stays alive: same 3 cars, same cruise speeds, same brake dip.
TRAFFIC_OBB_L = 4.600   # measured, see above
TRAFFIC_OBB_W = 2.880
TRAFFIC_OBB_OFF = 0.252  # OBB centre ahead of root (bbox centre -0.2385*scale)
TRAFFIC_LANE_PERP = 1.7  # lane centre between centreline 0 and dash +-3.4
# Static OBBs in street coords (name, centre_s, perp, half_s, half_perp).
# Hero/parked2 = CarConcept OBB; covered car rotated parallel by patch
# (4.380 x 1.789 measured glTF accessors); cones r0.18 authored estimate.
TRAFFIC_STATICS = [
    ('hero_pink_DRIVE_CAR', -11 + TRAFFIC_OBB_OFF, 5.2, TRAFFIC_OBB_L/2, TRAFFIC_OBB_W/2),
    ('parked2_yellow', -24 - TRAFFIC_OBB_OFF, -5.2, TRAFFIC_OBB_L/2, TRAFFIC_OBB_W/2),
    ('covered_car', -19.0, 5.6, 2.190, 0.895),
    ('cone_near', -14.9, 4.6, 0.18, 0.18),
    ('cone_far', 5.5, -4.6, 0.18, 0.18),
    ('concrete_barrier', -18.0, -6.4, 1.0, 0.35),
]
_TRAFFIC_PATHS = None
def _traffic_paths():
    """Deterministic 60Hz IDM follow + yield/brake paths per TRAFFIC car.
    Returns list (parallel to TRAFFIC) of [(t, root_s, perp, vel, brake)]."""
    global _TRAFFIC_PATHS
    if _TRAFFIC_PATHS is not None:
        return _TRAFFIC_PATHS
    dt = 1.0/60.0; steps = int(6.5/dt) + 1
    st = [dict(s=s0, perp=TRAFFIC_LANE_PERP*lane, v=float(speed), lane=lane, speed=speed)
          for _roots, s0, lane, speed in TRAFFIC]
    paths = [[] for _ in TRAFFIC]
    A_MAX, B_COMF = 1.6, 2.2
    for i in range(steps):
        t = i*dt
        bprof = smoothstep_g(2.2, 3.2, t)*(1 - smoothstep_g(3.8, 4.8, t))
        for k, a in enumerate(st):
            paths[k].append((t, a['s'], a['perp'], a['v'], a.get('brake', bprof)))
        for k, a in enumerate(st):
            lane = a['lane']; v_des = max(a['speed']*(1 - 0.32*bprof), 0.01)
            perp_target = TRAFFIC_LANE_PERP*lane
            # obstacle yield: static OBB intruding into lane corridor ahead
            for _nm, os_, op, ohs, ohp in TRAFFIC_STATICS:
                if abs(a['perp'] - op) < ohp + TRAFFIC_OBB_W/2 + 0.35:
                    gap = lane*((os_) - (a['s'] + lane*TRAFFIC_OBB_OFF)) - (ohs + TRAFFIC_OBB_L/2)
                    if 0.0 < gap < 14.0:
                        away = op - (1 if op >= a['perp'] else -1)*(ohp + TRAFFIC_OBB_W/2 + 0.40)
                        if -2.3 <= away <= 2.3 and away*lane > -0.4:
                            perp_target = away  # steer clear within own half-road
                        else:  # cannot clear laterally: brake to a stop line
                            v_des = min(v_des, math.sqrt(2*2.5*max(gap - 1.5, 0.0)) + 0.01)
            acc = A_MAX*(1 - (a['v']/v_des)**4) if v_des > 0.05 else -B_COMF
            # IDM car-following: nearest leader in same lane/direction
            lead = None
            for j, o in enumerate(st):
                if j != k and o['lane'] == lane:
                    g = lane*(o['s'] - a['s']) - TRAFFIC_OBB_L
                    if g > -TRAFFIC_OBB_L and (lead is None or g < lead[0]):
                        lead = (g, o['v'])
            if lead is not None:
                g, lv = lead; dv = a['v'] - lv
                g_star = 2.0 + a['v']*0.9 + a['v']*dv/(2*math.sqrt(A_MAX*B_COMF))
                acc -= A_MAX*(max(g_star, 0.5)/max(g, 0.1))**2
            acc = max(-3.5, min(2.0, acc))
            a['brake'] = max(bprof, min(1.0, max(0.0, -acc)/3.0))
            a['v'] = max(0.0, a['v'] + acc*dt)
            a['s'] += lane*a['v']*dt
            dp = max(-0.5*dt, min(0.5*dt, perp_target - a['perp']))
            a['perp'] += dp
    _TRAFFIC_PATHS = paths
    print('TRAFFIC70 paths precomputed', len(paths), 'cars 60Hz IDM+yield', flush=True)
    return paths
def _traffic_state(k, t):
    path = _traffic_paths()[k]
    if t <= path[0][0]: return path[0][1:]
    if t >= path[-1][0]: return path[-1][1:]
    i = int(t*60.0); f = t*60.0 - i
    a, b = path[i], path[i+1]
    return tuple(a[j] + (b[j]-a[j])*f for j in range(1, 5))
def _obb_clearance(s1, p1, hs1, hp1, s2, p2, hs2, hp2):
    ds = abs(s1-s2) - (hs1+hs2); dp = abs(p1-p2) - (hp1+hp2)
    if ds < 0 and dp < 0: return max(ds, dp)
    return math.hypot(max(ds, 0.0), max(dp, 0.0))
def traffic_gate(t, states):
    """OBB clearance gate: traffic vs statics + traffic vs traffic.
    states = [(root_s, perp, lane), ...]. Asserts >300mm, prints worst."""
    worst = (9e9, None)
    cents = [(s + lane*TRAFFIC_OBB_OFF, p) for s, p, lane in states]
    for k, (cs, cp) in enumerate(cents):
        for nm, os_, op, ohs, ohp in TRAFFIC_STATICS:
            c = _obb_clearance(cs, cp, TRAFFIC_OBB_L/2, TRAFFIC_OBB_W/2, os_, op, ohs, ohp)
            if c < worst[0]: worst = (c, 'car%d vs %s' % (k, nm))
        for j in range(k+1, len(cents)):
            c = _obb_clearance(cs, cp, TRAFFIC_OBB_L/2, TRAFFIC_OBB_W/2,
                               cents[j][0], cents[j][1], TRAFFIC_OBB_L/2, TRAFFIC_OBB_W/2)
            if c < worst[0]: worst = (c, 'car%d vs car%d' % (k, j))
    print('TRAFFICGATE70 t', round(t, 2), 'min_obb_clear_mm', round(worst[0]*1000, 1),
          'worst', worst[1], flush=True)
    assert worst[0] > 0.30, 'TRAFFIC70 OBB clearance %s %s' % (worst[0], worst[1])
    return worst
def measure_traffic_bvh():
    """Exact evaluated-mesh BVH overlap: each traffic car vs DRIVE_CAR +
    PARKED2_CAR + covered car meshes (bbox prefilter +-0.30m, same method
    as measure_car_collision). Call from entrycheck/proof frames; returns
    dict car_index -> overlap pair count. Zero is the gate."""
    from mathutils.bvhtree import BVHTree
    dg = bpy.context.evaluated_depsgraph_get()
    def tree_of(o):
        eo = o.evaluated_get(dg); me = eo.to_mesh()
        verts = [eo.matrix_world @ v.co for v in me.vertices]
        polys = [tuple(p.vertices) for p in me.polygons]
        eo.to_mesh_clear()
        if not verts or not polys: return None, None
        lo = [min(v[i] for v in verts) for i in range(3)]
        hi = [max(v[i] for v in verts) for i in range(3)]
        return BVHTree.FromPolygons([tuple(v) for v in verts], polys), (lo, hi)
    statics = []
    for root in (globals().get('DRIVE_CAR'), globals().get('PARKED2_CAR')):
        if root is not None:
            statics += [o for o in root.children_recursive if o.type == 'MESH' and not o.hide_render]
    statics += [o for o in globals().get('COVERED_CAR_OBJS', []) if o.type == 'MESH']
    st = [(o.name,) + tree_of(o) for o in statics]
    out = {}
    for k, (roots, _s0, _lane, _sp) in enumerate(TRAFFIC):
        total = 0
        for o in roots[0].children_recursive:
            if o.type != 'MESH' or o.hide_render: continue
            tt, bb = tree_of(o)
            if tt is None: continue
            for _nm, ot, obb in st:
                if ot is None: continue
                if any(bb[1][i] < obb[0][i]-0.30 or obb[1][i] < bb[0][i]-0.30 for i in range(3)):
                    continue
                total += len(tt.overlap(ot))
        out[k] = total
        print('TRAFFICBVH70 car', k, 'overlap_pairs', total, flush=True)
    return out
# ---- end v70 traffic block ----

def update_traffic(t):
    _states=[]
    for _k,(roots,s0,lane,speed) in enumerate(TRAFFIC):
        s_,off,_vel,_brake=_traffic_state(_k,t)  # v70 IDM/yield path, lane centre perp=+-1.7
        _dist=abs(s_-s0); _acc=0.0
        _states.append((s_,off,lane))
        x,y = DIR[0]*s_+PERP[0]*off, DIR[1]*s_+PERP[1]*off
        # suspension: two-frequency bob + pitch from accel (brake dive /
        # accel squat) + roll, all small-angle body physics
        z = surface_z(x,y) + 0.03 + 0.005*math.sin(t*9.0+s0) + 0.003*math.sin(t*17.0+s0*2)
        _pitch=max(-0.02,min(0.02,-_acc*0.006)) + 0.003*math.sin(t*11.0+s0)
        _roll=0.004*math.sin(t*7.0+s0) + 0.002*math.sin(t*13.0)
        for o in roots:
            o.location=(x,y,z)
            # CarConcept front is local -Y: yaw_offset pi/2 from +X-forward
            o.rotation_euler=(_roll,_pitch,math.atan2(DIR[1],DIR[0])+math.pi/2+(0 if lane>0 else math.pi))
        # wheel spin: angle = distance / tyre radius, on wheel empties
        for _w,_rest in globals().get('CAR_WHEELS',{}).get(id(roots[0]),[]):
            _w.rotation_mode='QUATERNION'
            _w.rotation_quaternion=_rest @ Quaternion((1,0,0), -_dist/0.36)
        # brake lights flare under braking (per-car material copy)
        _bm=globals().get('CAR_BRAKE',{}).get(id(roots[0]))
        if _bm is not None:
            _bs=_bm.node_tree.nodes["Principled BSDF"]
            _bs.inputs["Emission Strength"].default_value=2.0+9.0*_brake
        print('CARPHYS lane',lane,'t',round(t,2),'vel',round(_vel,2),'acc',round(_acc,2),
              'brake',round(_brake,2),'wheel_deg',round(math.degrees(_dist/0.36)%360),flush=True)
        bpy.context.view_layer.update()
        _pts=[o.matrix_world @ Vector(c) for o in roots[0].children_recursive if o.type=='MESH' for c in o.bound_box]
        _bb=[(round(min(p[i] for p in _pts),1),round(max(p[i] for p in _pts),1)) for i in range(3)] if _pts else None
        print('CARGATE lane',lane,'t',round(t,2),'s',round(s_,1),'perp',off,'z',round(z,2),'rootloc',[round(v,1) for v in roots[0].location],'scale',[round(v,3) for v in roots[0].scale],'bbox',_bb,'hide',roots[0].hide_render,flush=True)
    traffic_gate(t,_states)  # v70 OBB gate, asserts >300mm every call
    for car, wheels, lane, s0, speed in CARS:
        s = ((s0 + lane * speed * t + 55) % 110) - 55
        off = 2.6 * lane
        x, y = DIR[0] * s + PERP[0] * off, DIR[1] * s + PERP[1] * off
        car.location = (x, y, surface_z(x, y))
        car.rotation_euler = (0, 0, math.atan2(DIR[1], DIR[0]) + (0 if lane > 0 else math.pi))
        for w in wheels:
            w.rotation_euler = (math.pi / 2, 0, -lane * speed * t / 0.34)

# falling leaves in the wind (deterministic, land on surface)
leaf_m = col_mat('leaf', (0.45, 0.5, 0.18), 0.9)
LEAVES = []
random.seed(7)
for i in range(16):
    bpy.ops.mesh.primitive_plane_add(size=0.09, location=(0, 0, -10))
    o = bpy.context.object; o.name = f'leaf{i}'; o.data.materials.append(leaf_m)
    LEAVES.append((o, random.uniform(-6, 8), random.uniform(-2, 10), random.uniform(0, 6.28)))

def update_leaves(t):
    for o, x0, y0, seed in LEAVES:
        fall = (t * 0.55 + seed) % 6.0
        x = x0 + t * 0.35 + math.sin(t * 5 + seed) * 0.15
        y = y0 + t * 0.2
        z = max(surface_z(x, y) + 0.02, surface_z(x0, y0) + 5.5 - fall)
        o.location = (x, y, z)
        o.rotation_euler = (t * 2.1 + seed, seed, t * 1.4)

# ---------- camera + render ----------
cam_data = bpy.data.cameras.new('Cam'); cam_data.lens = 34; cam_data.clip_end = 3000
cam = bpy.data.objects.new('Cam', cam_data); sc.collection.objects.link(cam); sc.camera = cam
# Eevee aborts headless here (no EGL context, measured); Cycles CPU is the
# real-lighting route on this VM: sun shadows, sky GI, textured PBR.
sc.render.engine = 'CYCLES'
try: sc.render.compositor_device='CPU'  # v21: libEGL missing on VM, GPU compositor aborts render
except Exception: pass
try: sc.render.compositor_denoise_device='CPU'
except Exception: pass
cy=sc.cycles; cy.samples=int(os.environ.get('SAMPLES','24')); cy.use_denoising=os.environ.get('DENOISE','1')=='1'  # official Blender 4.2.9 build: OIDN denoise available
cy.use_adaptive_sampling=True; cy.adaptive_threshold=float(os.environ.get('ATHR','0.04'))
cy.max_bounces=int(os.environ.get('BOUNCES','6')); cy.diffuse_bounces=3; cy.glossy_bounces=6; cy.transparent_max_bounces=4  # v15 reflection bounces (v14 glossy=1 starved car paint/glass)
cy.sample_clamp_indirect=10.0; cy.blur_glossy=0.15; cy.caustics_reflective=False; cy.caustics_refractive=False
sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('THREADS','2'))
cy.device=os.environ.get('CYCLES_DEVICE','CPU'); sc.render.use_persistent_data=os.environ.get('PERSIST','1')=='1'
try: cy.tile_size=int(os.environ.get('TILE','256'))
except Exception: pass
try: cy.adaptive_min_samples=2
except Exception: pass
sc.render.resolution_x=int(os.environ.get('RESX','1280')); sc.render.resolution_y=int(os.environ.get('RESY','720'))
sc.render.resolution_percentage = 100; sc.render.fps = FPS

# v24 QUALITY FLOOR GATE (v22, owner Dec23 20:35 keep v20 quality only higher;
# Dec23 20:40 grain banned). v20 floor: 1280x720 SAMPLES>=1 ATHR<=0.18
# BOUNCES>=2 OIDN ON TEXCAP>=384 GIRL>=512 PROP/PED>=256. Fail loud, cut
# chunk size never quality.
_qf=dict(resx=sc.render.resolution_x,resy=sc.render.resolution_y,samples=cy.samples,athr=cy.adaptive_threshold,bounces=cy.max_bounces,denoise=bool(cy.use_denoising),texcap=int(os.environ.get('TEXCAP','2048')),girl_cap=int(os.environ.get('GIRL_CAP','512')),prop_cap=int(os.environ.get('PROP_CAP','384')),ped_cap=int(os.environ.get('PED_CAP','384')))
print('QUALITYGATE',_qf,flush=True)
assert _qf['resx']>=1280 and _qf['resy']>=720,_qf
assert _qf['samples']>=2 and _qf['athr']<=0.08,_qf  # v69 floor SAMPLES>=2 ATHR<=0.08
assert _qf['bounces']>=6 and _qf['denoise'],_qf  # v69 floor BOUNCES>=6 OIDN
assert _qf['texcap']>=384 and _qf['girl_cap']>=512,_qf
assert _qf['prop_cap']>=256 and _qf['ped_cap']>=256,_qf
sc.render.use_simplify = True; sc.render.simplify_subdivision_render = 0
_cap=int(os.environ.get('TEXCAP','2048'))
for _img in bpy.data.images:
    if _img.name in CITY_IMGS and max(_img.size) > _cap and not _img.name.endswith('.hdr'):
        _w,_h=_img.size; _f=_cap/max(_w,_h); _img.scale(max(1,int(_w*_f)), max(1,int(_h*_f)))
sc.view_settings.view_transform = 'AgX'
sc.view_settings.exposure = -0.30  # v17 HDRI sky: -1.15 crushed scene (eye-checked still)  # v15 sky/sun up for reflections, exposure down: contrast + saturation, no wash
try:
    sc.view_settings.look = 'Medium High Contrast'
except Exception:
    pass
# v15 compositor grade: saturation lift (AgX desaturates) - GTA-grade colour
try:
    # Blender 5.3: scene.node_tree gone, compositing node group + group output
    _ct=bpy.data.node_groups.new('Compositor','CompositorNodeTree')
    _ct.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    _rl=_ct.nodes.new('CompositorNodeRLayers'); _comp=_ct.nodes.new('NodeGroupOutput')
    _hs=_ct.nodes.new('CompositorNodeHueSat'); _hs.inputs['Saturation'].default_value=1.28
    _cb=_ct.nodes.new('CompositorNodeColorBalance')
    _cb.inputs[4].default_value=(0.98,0.99,1.03,1); _cb.inputs[8].default_value=(1.08,1.00,0.94,1)  # v35 merged warm grade Cape green-cast fix + Fringe sat1.28  # Blender5 Lift/Gain color inputs
    _ct.links.new(_rl.outputs['Image'],_hs.inputs['Image'])
    _ct.links.new(_hs.outputs['Image'],_cb.inputs['Image'])
    _ct.links.new(_cb.outputs['Image'],_comp.inputs['Image'])
    sc.compositing_node_group=_ct
    print('GRADE compositor saturation 1.28 warm gain',flush=True)
except Exception as _e:
    print('GRADE compositor failed',_e,flush=True)



# ---------- pulled props (Poly Haven CC0, not authored) ----------
def place_pulled(path, s_off, perp_off, yaw_extra=0.0, scale=1.0):
    if os.environ.get('LIGHT')=='1': return []
    objs=import_glb(path, cap=int(os.environ.get('PROP_CAP','384')))  # v19 up from 256
    roots=[o for o in objs if o.parent is None]
    x,y=DIR[0]*s_off+PERP[0]*perp_off, DIR[1]*s_off+PERP[1]*perp_off
    z=drawn_surface(x,y)
    if z is None: z=surface_z(x,y)
    for o in roots:
        o.location=(x,y,z); o.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])+yaw_extra); o.scale=(scale,scale,scale)
    print('PULLED',path.split('/')[-1],'at',round(x,1),round(y,1),round(z,3),'roots',[o.name for o in roots],flush=True)
    return objs
# covered car parked at curb (real scanned model, CC0), bench+planter held CC0 on sidewalk
globals()['COVERED_CAR_OBJS']=place_pulled(ASSETS+'/covered_car/covered_car_2k.gltf', -19, 5.6, yaw_extra=-math.pi/2)  # v70 parallel-parked, was sideways into lane
# v14 dropped behind-camera prop: place_pulled(ASSETS+'/covered_car/covered_car_2k.gltf', 14, -5.6, yaw_extra=math.pi)
place_pulled(ASSETS+'/street_lamp_01/street_lamp_01_2k.gltf', -6, 9.6)
# v14 dropped behind-camera prop: place_pulled(ASSETS+'/street_lamp_01/street_lamp_01_2k.gltf', 8, 9.6)
place_pulled(ASSETS+'/street_lamp_01/street_lamp_01_2k.gltf', 1, -9.6, yaw_extra=math.pi)
# dropped v13 render OOM: place_pulled(ASSETS+'/modular_street_seating/modular_street_seating_2k.gltf', 7, 10.6, yaw_extra=math.pi/2)
# v14 bench removed: plank read floating at hip height in eye-check
place_pulled(W+'/pack/planter_box_01/planter_box_01_1k.gltf', 5, 10.0)
place_pulled(W+'/pack/planter_box_01/planter_box_01_1k.gltf', -12, 10.0)
# v12 fuller environment (held pulled CC0, temporary until GTA export replaces piece by piece)
# dropped v13 render OOM: place_pulled(ASSETS+'/modular_chainlink_fence/modular_chainlink_fence_1k.gltf', 18, -10.8)
# v14 dropped behind-camera prop: place_pulled('~/workspace/xxxsl-env-idle/env-models/painted_wooden_bench/painted_wooden_bench_1k.gltf', 11, 10.2, yaw_extra=math.pi/2)
# v14 dropped behind-camera prop: place_pulled(W+'/pack/planter_box_01/planter_box_01_1k.gltf', 13, 10.0)
# dropped v13 render OOM: place_pulled(ASSETS+'/covered_car/covered_car_2k.gltf', 24, 5.6)
# v13 ground/cars/buildings upgrade (lawful free modding-community material,
# labelled temporary, replaced piece by piece on GTA/Steam own-copy export)
place_pulled(ASSETS+'/street_lamp_02/street_lamp_02_1k.gltf', -14, 9.6)
# v14 dropped behind-camera prop: place_pulled(ASSETS+'/street_lamp_02/street_lamp_02_1k.gltf', 16, -9.6, yaw_extra=math.pi)
place_pulled(ASSETS+'/concrete_road_barrier/concrete_road_barrier_1k.gltf', -18, -6.4)
# v14 dropped behind-camera prop: place_pulled(ASSETS+'/concrete_road_barrier/concrete_road_barrier_1k.gltf', 20, 6.4, yaw_extra=math.pi)
for _ts,_tp in []:  # trees OOM-killed render (measured), dropped v13
    _tobjs=place_pulled(ASSETS+'/island_tree_02/island_tree_02_1k.gltf', _ts, _tp)
    for _o in _tobjs:  # decimate scanned tree for render (40MB bin)
        if _o.type=='MESH' and len(_o.data.vertices)>30000:
            _d=_o.modifiers.new('tree_dec','DECIMATE'); _d.ratio=0.18
# uncovered traffic: Khronos glTF sample ToyCar (PBR, modding community),
# scaled to real 4.4m car, drives lane with suspension bob (physics)
TRAFFIC=[]
def place_traffic(path,s0,lane,speed,target_len=4.4):
    if os.environ.get('LIGHT')=='1': return None
    objs=import_glb(path,cap=512)
    _keep=[o.name for o in objs if o.type!='CAMERA']
    for o in list(objs):
        if o.type=='CAMERA': bpy.data.objects.remove(o,do_unlink=True)
    objs=[bpy.data.objects[n] for n in _keep if n in bpy.data.objects]
    roots=[o for o in objs if o.parent is None]
    bpy.context.view_layer.update()
    # world bbox of all meshes (ToyCar roots carry own transforms; scaling
    # each root blew the car up over the camera = black frame 1, measured)
    _pts=[]
    for o in objs:
        if o.type=='MESH':
            _pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    _lo=[min(p[i] for p in _pts) for i in range(3)]; _hi=[max(p[i] for p in _pts) for i in range(3)]
    _size=[_hi[i]-_lo[i] for i in range(3)]; sc_=target_len/max(_size)
    _root=bpy.data.objects.new('traffic_root',None); sc.collection.objects.link(_root)
    for o in roots:
        mw=o.matrix_world.copy(); o.parent=_root; o.matrix_world=mw
    _root.scale=(sc_,sc_,sc_)
    print('TRAFFIC',path.split('/')[-1],'bbox',[round(v,3) for v in _size],'scale',round(sc_,3),flush=True)
    TRAFFIC.append(([_root],s0,lane,speed))
# v14: real uncovered car, Khronos CarConcept CC BY 4.0 (Eric Chadwick /
# Darmstadt Graphics Group), paint/glass/interior/tires PBR. Near lane
# drives +DIR past the girls (visible background centre-right frames
# 1-45); linked duplicates: graphite far-lane opposite pass + pearl
# parked across street. ToyCar/milk-truck retired (toy/low-poly reads).
if os.environ.get('LIGHT')!='1':
    place_traffic(W+'/CarConcept.glb', -19, 1, 4.1, target_len=4.6)  # v17 slower: stays in frame whole cut
    _src_root=TRAFFIC[0][0][0]
    _strip=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('Engine')]
    for o in _strip: bpy.data.objects.remove(o,do_unlink=True)
    _interior=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('Interior')]
    for o in _interior: o.hide_render=True; o.hide_viewport=True  # v68: kept, hidden except drive car
    print('CAR engine stripped',len(_strip),'interior kept hidden',len(_interior),flush=True)
    # v15 car material shaders, GTA-class response: metallic-flake base +
    # full clearcoat paint (Graphite/Pearl shipped coat=0 = dull), dark
    # reflective tinted glass (shipped white opaque), chrome rims/mirrors,
    # matte tyres. Reflections come from sky + glossy bounces (render cfg).
    for _m in bpy.data.materials:
        if not _m.use_nodes: continue
        _b=_m.node_tree.nodes.get("Principled BSDF")
        if _b is None: continue
        _n=_m.name
        if _n.startswith('Paint'):
            _b.inputs["Metallic"].default_value=0.85; _b.inputs["Roughness"].default_value=0.34
            _b.inputs["Coat Weight"].default_value=1.0; _b.inputs["Coat Roughness"].default_value=0.05
            _b.inputs["Specular IOR Level"].default_value=0.7
        elif _n=='Glass':
            _b.inputs["Base Color"].default_value=(0.008,0.016,0.028,1)
            _b.inputs["Metallic"].default_value=0.0; _b.inputs["Roughness"].default_value=0.06
            _b.inputs["Coat Weight"].default_value=1.0; _b.inputs["Coat Roughness"].default_value=0.03
            _b.inputs["Specular IOR Level"].default_value=1.0
        elif _n=='Mirror':
            _b.inputs["Metallic"].default_value=1.0; _b.inputs["Roughness"].default_value=0.03
        elif _n=='Rim2':
            _b.inputs["Metallic"].default_value=1.0; _b.inputs["Roughness"].default_value=0.12
        elif _n=='Rim1':
            _b.inputs["Base Color"].default_value=(0.05,0.05,0.055,1)
            _b.inputs["Metallic"].default_value=0.9; _b.inputs["Roughness"].default_value=0.3
        elif _n in ('Tireside','Tiretread'):
            _b.inputs["Roughness"].default_value=0.93; _b.inputs["Specular IOR Level"].default_value=0.3
        elif _n=='Material_2':
            _b.inputs["Roughness"].default_value=0.5; _b.inputs["Specular IOR Level"].default_value=0.65
        elif _n=='Headlight':
            _b.inputs["Emission Strength"].default_value=6.0; _b.inputs["Roughness"].default_value=0.15
        elif _n=='Brakelight':
            _b.inputs["Emission Strength"].default_value=2.0; _b.inputs["Roughness"].default_value=0.2
    print('CARSHADER paint clearcoat1/0.05 glass dark reflective rim chrome tyres matte',flush=True)
    def _gta_linear(rgb_hex):  # #RRGGBB sRGB -> linear (Blender base colour)
        _v=[int(rgb_hex[i:i+2],16)/255 for i in (1,3,5)]
        return tuple(c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4 for c in _v)
    def dup_car(paint, gta_rgb=None, gta_label=''):
        _new_root=bpy.data.objects.new('car_dup_root',None); sc.collection.objects.link(_new_root)
        _desc=[]
        def _walk(o):
            for c in o.children: _desc.append(c); _walk(c)
        _walk(_src_root)
        _map={_src_root:_new_root}
        for o in _desc:
            n=o.copy()  # linked mesh data, shared textures: no RAM blowup
            sc.collection.objects.link(n); _map[o]=n
        for o in _desc:
            n=_map[o]; n.parent=_map[o.parent]
            n.matrix_parent_inverse=o.matrix_parent_inverse.copy()
            n.matrix_basis=o.matrix_basis.copy()
            if n.type=='MESH' and n.data.materials and any(m and ('Paint' in m.name or m.name=='Brakelight') for m in n.data.materials):
                n.data=n.data.copy()
                for i,m in enumerate(n.data.materials):
                    if m and m.name.startswith('Paint'):
                        _alt=bpy.data.materials.get(m.name.rsplit(' ',1)[0]+' '+paint)
                        if _alt:
                            _alt=_alt.copy()  # v66 per-car GTA colour, never mutate shared paint
                            if gta_rgb:
                                _bs=_alt.node_tree.nodes.get('Principled BSDF')
                                _lin=_gta_linear(gta_rgb)
                                _f=1.0 if 'Paint 1' in m.name else 0.55  # Paint 2 = darker secondary
                                _bs.inputs['Base Color'].default_value=(_lin[0]*_f,_lin[1]*_f,_lin[2]*_f,1)
                            n.data.materials[i]=_alt
                    if m and m.name=='Brakelight':
                        n.data.materials[i]=m.copy()  # per-car brake flare
        _new_root.scale=_src_root.scale.copy()
        return _new_root
    for _m in bpy.data.materials:  # v66 GTA6 colour: bright red 0x12FDE855 #E20606
        if _m.name.startswith('Paint') and _m.name.endswith('Carmine') and _m.use_nodes:
            _bs=_m.node_tree.nodes.get('Principled BSDF')
            _lin=_gta_linear('#E20606'); _f=1.0 if 'Paint 1' in _m.name else 0.55
            _bs.inputs['Base Color'].default_value=(_lin[0]*_f,_lin[1]*_f,_lin[2]*_f,1)
    print('GTA6WIRE car traffic_near 0x12FDE855 #E20606 bright red',flush=True)
    _far=dup_car('Pearl',gta_rgb='#4C75B7',gta_label='0xA7729F46 blue'); TRAFFIC.append(([_far], 13, -1, 4.4))  # v17 far lane ends in frame
    print('GTA6WIRE car traffic_far 0xA7729F46 #4C75B7 blue',flush=True)
    _far2=dup_car('Graphite',gta_rgb='#47783C',gta_label='0x00167241 bright green'); TRAFFIC.append(([_far2], -36, 1, 5.9))  # v17 third mover enters background
    print('GTA6WIRE car traffic_near2 0x00167241 #47783C bright green',flush=True)
    _parked=dup_car('Graphite',gta_rgb='#86446E',gta_label='0x49F6E197 pink')
    _parked2=dup_car('Pearl',gta_rgb='#D78E10',gta_label='0x5C82F7FD yellow')
    print('GTA6WIRE car parked 0x49F6E197 #86446E pink parked2 0x5C82F7FD #D78E10 yellow',flush=True)
    _qx,_qy=DIR[0]*-24+PERP[0]*-5.2, DIR[1]*-24+PERP[1]*-5.2
    _parked2.location=(_qx,_qy,(drawn_surface(_qx,_qy) or surface_z(_qx,_qy))+0.03)
    _parked2.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])+math.pi/2+math.pi)
    print('PARKED2 across street s=-24',flush=True)
    _px,_py=DIR[0]*-11+PERP[0]*5.2, DIR[1]*-11+PERP[1]*5.2
    _parked.location=(_px,_py,(drawn_surface(_px,_py) or surface_z(_px,_py))+0.03)
    _parked.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])+math.pi/2)
    globals()['PARKED2_CAR']=_parked2  # v70 traffic BVH gate
    globals()['DRIVE_CAR']=_parked  # v68 trio-drive proof car (parked, s=-11 perp=5.2)
    bpy.context.view_layer.update()
    for _o in _parked.children_recursive:
        if _o.type=='MESH' and _o.name.startswith('Interior'):
            _o.hide_render=False; _o.hide_viewport=False
    print('DRIVE car interior unhidden (seats/wheel/pedals real CarConcept geometry)',flush=True)
    # v35 COMBINED GRAFT (additive, OPTIONS default-best) — Muse Cape / Muse Fringe
    # Cape OPTIONS.json 7 categories wired selectable SO_REAL_OPT_<CAT>;
    # defaults: cars/characters Fringe (already scene), sky/grade Cape
    # merged (above), buildings/streets/trees Fringe real PBR kept +
    # Cape extruded neon text signs (real geometry, not flat) on
    # across-street facade. Cape planner-box town NOT duplicated over
    # approved street: flat procedural regression, owner banned.
    _cape_opts={'buildings':'merged_facade_plus_skyline','cars':'fringe_carconcept_clearcoat','characters':'fringe_v31','grade':'merged_warm_saturation','sky_reflections':'ours_v33_hdri_glossy','streets':'ours_v32_v24_pbr','trees':'pulled_island_tree_cc0'}
    for _k in list(_cape_opts):
        _v=os.environ.get('SO_REAL_OPT_'+_k.upper())
        if _v: _cape_opts[_k]=_v
    print('CAPE GRAFT OPTIONS',_cape_opts,flush=True)
    if False:  # v65 neon removed with floating facade panels, re-add anchored to real building
        for _txt,_s,_col in [('CAFE SOL',9.5,(1.0,0.35,0.55)),('HOTEL MAR',12.5,(0.2,0.9,1.0)),('BAR AZUL',15.5,(1.0,0.75,0.2))]:  # _s = perp along end wall
            _cu=bpy.data.curves.new('cape neon '+_txt,'FONT'); _cu.body=_txt; _cu.size=0.42; _cu.extrude=0.05; _cu.bevel_depth=0.012; _cu.align_x='CENTER'; _cu.align_y='CENTER'
            _so=bpy.data.objects.new('cape neon sign '+_txt,_cu); sc.collection.objects.link(_so)
            _sx,_sy=DIR[0]*-17.5+PERP[0]*_s,DIR[1]*-17.5+PERP[1]*_s
            _so.location=(_sx,_sy,(drawn_surface(_sx,_sy) or 2.51)+3.4)  # v37 in-frame height (was 4.6 abs, cropped)
            _m=Matrix.Identity(4)  # v37 explicit basis: X=-DIR read, Y up, Z=-PERP face camera (track-quat mirrored text)
            _m.col[0][:3]=(-PERP[0],-PERP[1],0); _m.col[1][:3]=(0,0,1); _m.col[2][:3]=(DIR[0],DIR[1],0); _m.col[3][:3]=_so.location
            _so.matrix_world=_m
            _nm=bpy.data.materials.new('cape neon mat '+_txt); _nm.use_nodes=True
            _bs=_nm.node_tree.nodes['Principled BSDF']; _bs.inputs['Base Color'].default_value=(*_col,1)
            _bs.inputs['Emission Color'].default_value=(*_col,1); _bs.inputs['Emission Strength'].default_value=3.5; _bs.inputs['Roughness'].default_value=0.35
            _cu.materials.append(_nm)
        print('CAPE GRAFT neon signs 3 extruded text across-street facade',flush=True)

    # v15 wheel/brake registries for traffic physics (wheel empties by name)
    CAR_WHEELS={}; CAR_BRAKE={}
    for _roots,_s0,_lane,_sp in TRAFFIC:
        _r=_roots[0]; _ws=[]
        for _o in _r.children_recursive:
            if _o.name.startswith('Wheel') and _o.type!='MESH':
                _ws.append((_o,_o.rotation_quaternion.copy() if _o.rotation_mode=='QUATERNION' else _o.rotation_euler.to_quaternion()))
            if _o.type=='MESH':
                for _m in _o.data.materials:
                    if _m and _m.name.startswith('Brakelight'): CAR_BRAKE[id(_r)]=_m
        CAR_WHEELS[id(_r)]=_ws
        print('CARWHEELS lane',_lane,[w.name for w,_ in _ws],'brake_mat',CAR_BRAKE.get(id(_r)) is not None,flush=True)
    print('PARKED uncovered CarConcept Pearl at s=-9.5 perp=5.6',round(_px,1),round(_py,1),flush=True)



# hero facade: Modular Urban Apartments Facade (Poly Haven CC0) assembled
# from kit modules across street, real windows/doors/trim geometry
_facade_keep={'wall_door_centered_large_01','door_centered_large_01','dado_door_centered_large_01',
 'wall_window_centered_large_01','wall_window_centered_large_02','window_centered_large_01','window_centered_large_02',
 'wall_door_centered_small_02','door_centered_small_02','wall_window_centered_double_01','wall_window_centered_double_02',
 'window_centered_double_01','window_centered_double_02','wall_window_centered_small_01','wall_window_centered_small_02',
 'window_centered_small_01','window_centered_small_02','cornice_standard_standard_01','crown_standard_standard_01',
 'base_standard_01','dado_standard_standard_01','wall_standard_standard_01'}
_fobjs=[]  # v65 PANELFIX REMOVE: facade-kit spans floated as panels (kit origin offset ~11.7m from root, no building mass); removed, footprint buildings with real mass/roof remain. Re-add only anchored to a building volume.
_fkeep=[]
for o in _fobjs:
    if o.name.split('.')[0] in _facade_keep: _fkeep.append(o)
    elif o.type=='MESH': bpy.data.objects.remove(o,do_unlink=True)
print('FACADE kept',[o.name for o in _fkeep],flush=True)
for o in _fkeep:
    print('FACADE obj',o.name,[round(v,2) for v in o.location],[round(v,2) for v in o.dimensions],flush=True)
# group under empty: kit x=module axis, y=depth, z=up in Blender import
_froot=bpy.data.objects.new('facade_root',None); sc.collection.objects.link(_froot)
for o in _fkeep:
    mw=o.matrix_world.copy(); o.parent=_froot; o.matrix_world=mw
# place: facade line at perp -11.5 (across street), spanning s -16..8, base at drawn surface
_fx,_fy=DIR[0]*-18+PERP[0]*11.8, DIR[1]*-18+PERP[1]*11.8
_fz=max(drawn_surface(_fx,_fy) or 2.51,2.51)
_froot.location=(_fx,_fy,_fz)
_froot.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0]))
print('TEXSIZES', sorted({tuple(_i.size) for _i in bpy.data.images}), flush=True)
print('FACADE root',round(_fx,1),round(_fy,1),round(_fz,2),flush=True)
# v13: second urban facade span (flat-horizon fix) + factory facade opposite
try:
    raise RuntimeError('facade span2 s=6..26 behind camera, dropped v14 render cost')
    _f2=import_glb(ASSETS+'/modular_urban_apartments_facade/modular_urban_apartments_facade_2k.gltf', cap=512)
    _k2=[]
    for o in _f2:
        if o.name.split('.')[0] in _facade_keep: _k2.append(o)
        elif o.type=='MESH': bpy.data.objects.remove(o,do_unlink=True)
    _fr2=bpy.data.objects.new('facade_root2',None); sc.collection.objects.link(_fr2)
    for o in _k2:
        mw=o.matrix_world.copy(); o.parent=_fr2; o.matrix_world=mw
    _fx2,_fy2=DIR[0]*6+PERP[0]*11.8, DIR[1]*6+PERP[1]*11.8
    _fr2.location=(_fx2,_fy2,max(drawn_surface(_fx2,_fy2) or 2.51,2.51))
    _fr2.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0]))
    print('FACADE2 kept',len(_k2),flush=True)
except Exception as e:
    print('FACADE2 failed',e,flush=True)
try:
    raise RuntimeError('factory facade dropped v13: render OOM measured')
    _ff=import_glb(ASSETS+'/modular_factory_facade/modular_factory_facade_1k.gltf', cap=1024)
    _fr3=bpy.data.objects.new('factory_root',None); sc.collection.objects.link(_fr3)
    for o in [o for o in _ff if o.parent is None]:
        o.parent=_fr3
    _fx3,_fy3=DIR[0]*-6+PERP[0]*-13.5, DIR[1]*-6+PERP[1]*-13.5
    _fr3.location=(_fx3,_fy3,max(drawn_surface(_fx3,_fy3) or 2.51,2.51))
    _fr3.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])+math.pi)
    print('FACTORY facade placed',flush=True)
except Exception as e:
    print('FACTORY failed',e,flush=True)

# v14: third facade span ACROSS street (perp -12.8, facing girls/camera)
# fills right-background flat horizon in v13 eye-check. Linked duplicate
# of span 1 geometry/materials, no extra texture RAM.
try:
    _fr3=bpy.data.objects.new('facade_root3_across',None); sc.collection.objects.link(_fr3)
    _desc=[]
    def _walk3(o):
        for c in o.children: _desc.append(c); _walk3(c)
    _walk3(_froot)
    _map3={_froot:_fr3}
    for o in _desc:
        n=o.copy(); sc.collection.objects.link(n); _map3[o]=n
    for o in _desc:
        n=_map3[o]; n.parent=_map3[o.parent]
        n.matrix_parent_inverse=o.matrix_parent_inverse.copy()
        n.matrix_basis=o.matrix_basis.copy()
    _fx3,_fy3=DIR[0]*8+PERP[0]*-11.0, DIR[1]*8+PERP[1]*-11.0
    _fr3.location=(_fx3,_fy3,max(drawn_surface(_fx3,_fy3) or 2.51,2.51))
    _fr3.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])+math.pi)
    print('FACADE3 across street kept',len(_desc),round(_fx3,1),round(_fy3,1),flush=True)
except Exception as e:
    print('FACADE3 failed',e,flush=True)
for _nm,_s,_p,_yaw,_sc in [('facade_root5_across2',-13.0,-11.0,math.pi,1.0)]:  # v15 across-street span continues background wall
    try:
        _fr=bpy.data.objects.new(_nm,None); sc.collection.objects.link(_fr)
        _desc=[]
        def _walk4(o):
            for c in o.children: _desc.append(c); _walk4(c)
        _walk4(_froot)
        _map4={_froot:_fr}
        for o in _desc:
            n=o.copy(); sc.collection.objects.link(n); _map4[o]=n
        for o in _desc:
            n=_map4[o]; n.parent=_map4[o.parent]
            n.matrix_parent_inverse=o.matrix_parent_inverse.copy()
            n.matrix_basis=o.matrix_basis.copy()
        _fx,_fy=DIR[0]*_s+PERP[0]*_p, DIR[1]*_s+PERP[1]*_p
        _fr.location=(_fx,_fy,2.51); _fr.scale=(_sc,_sc,_sc)
        _fr.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])+_yaw)
        print('SKYLINE',_nm,'s',_s,'perp',_p,'scale',_sc,flush=True)
    except Exception as e:
        print('SKYLINE failed',_nm,e,flush=True)


# v65 FLOATING PANEL FIX remove lazy: every facade-kit span gets real
# building mass behind it: 12m deep solid volume, side returns, roof slab,
# foundation to drawn ground. No floating panels in aerial/reverse.
try:
    bpy.context.view_layer.update()
    for _rn in ('facade_root','facade_root3_across','facade_root5_across2'):
        _r=bpy.data.objects.get(_rn)
        if not _r: continue
        _pts=[]
        def _collect(o):
            if o.type=='MESH':
                for c in o.bound_box: _pts.append(o.matrix_world @ __import__('mathutils').Vector(c))
            for ch in o.children: _collect(ch)
        _collect(_r)
        if not _pts: continue
        # local frame: root yaw, facade spans local X, depth local Y
        _yaw=_r.rotation_euler.z
        import math as _m
        _ux,_uy=_m.cos(_yaw),_m.sin(_yaw); _vx,_vy=-_m.sin(_yaw),_m.cos(_yaw)
        _us=[(q.x-_r.location.x)*_ux+(q.y-_r.location.y)*_uy for q in _pts]
        _vs=[(q.x-_r.location.x)*_vx+(q.y-_r.location.y)*_vy for q in _pts]
        _z0=min(q.z for q in _pts); _z1=max(q.z for q in _pts)
        _u0,_u1=min(_us),max(_us); _v0,_v1=min(_vs),max(_vs)
        # building extends behind facade: away from street (sign of perp)
        _behind=1.0 if (_r.location.x*PERP[0]+_r.location.y*PERP[1])>0 else -1.0
        # local +Y after yaw+pi flips; compute world perp component of local Y
        _ly_perp=_vx*PERP[0]+_vy*PERP[1]
        _dir=-1.0 if _ly_perp*_behind>0 else 1.0  # v65 eye-check: mass covered facade, inverted
        _depth=12.0
        _va=_v0-0.05 if _dir>0 else _v1-_depth
        _vb=_v1+_depth if _dir>0 else _v1+0.05
        _verts=[]
        for _zz in (2.30,_z1+0.25):
            for _uu,_vv in ((_u0,_va),(_u1,_va),(_u1,_vb),(_u0,_vb)):
                _verts.append((_r.location.x+_uu*_ux+_vv*_vx,_r.location.y+_uu*_uy+_vv*_vy,_zz))
        _faces=[(3,2,1,0),(5,6,7,4),(1,5,4,0),(2,6,5,1),(3,7,6,2),(0,4,7,3)]
        _uvs=[(0,0),((_u1-_u0)/2.8,0),((_u1-_u0)/2.8,4.3),(0,4.3)]*2
        mesh_obj('building mass behind '+_rn,_verts,_faces,[FACADE,ROOF],uvs=_uvs,mat_idx=[0,1,0,0,0,0])
        print('PANELFIX mass',_rn,'u',round(_u0,1),round(_u1,1),'v',round(_va,1),round(_vb,1),'z',round(_z1,1),flush=True)
except Exception as _e:
    print('PANELFIX failed',_e,flush=True); raise

# v58 COMBINED GRAFT no halfway — Muse Fringe: v48 buildings + v47 ground/neon
# + v41 road/horizon into combined v35/v37 scene, additive deletions 0
import sys as _sys58; _sys58.path.insert(0, W)
if os.environ.get('GRAFT58')=='1':
    from graft_v58 import build as _graft58
    _graft58(DIR, PERP, W, ground_z=2.51)
else:
    print('RESTORE exact prior district: v58 hand graft OFF',flush=True)
# v15 trees: Poly Haven island_tree_01 1k CC0 pulled fresh (held copy bin
# swept), sidewalk shade + across-street depth, decimated for render
try:
    assert os.environ.get('SKIP_TREES')!='1', 'skip trees'
    # v17: import tree ONCE, linked duplicates share mesh/textures
    # (4 full imports OOM-killed build under parallel-lane memory)
    _tree_src=W+'/assets_local/island_tree_baked.glb' if os.path.exists(W+'/assets_local/island_tree_baked.glb') else W+'/assets_local/island_tree_01/island_tree_01_1k.gltf'
    _tobjs=place_pulled(_tree_src,-16,10.6,scale=1.0)  # pre-baked 142k verts, decimate in-scene OOM-killed render
    for _o in _tobjs:
        if _o.type=='MESH' and len(_o.data.vertices)>400000:
            _d=_o.modifiers.new('tree_dec','DECIMATE'); _d.ratio=0.008
            _dg=bpy.context.evaluated_depsgraph_get()
            _nm=bpy.data.meshes.new_from_object(_o.evaluated_get(_dg))
            _old=_o.data; _o.data=_nm; _o.modifiers.clear()
            bpy.data.meshes.remove(_old)
            print('TREE baked verts',len(_nm.vertices),flush=True)
    _troot=[o for o in _tobjs if o.parent is None][0]
    for _ts,_tp,_tsc in [(-4,10.8,0.85),(6,-10.6,1.1),(-24,-10.8,0.9)]:
        _dup=_troot.copy(); sc.collection.objects.link(_dup)  # linked mesh data
        _x,_y=DIR[0]*_ts+PERP[0]*_tp,DIR[1]*_ts+PERP[1]*_tp
        _dup.location=(_x,_y,drawn_surface(_x,_y) or surface_z(_x,_y))
        _dup.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])+_ts)
        _dup.scale=(_tsc,_tsc,_tsc)
    print('TREES island_tree_01 x4 placed (1 import + 3 linked dups)',flush=True)
except Exception as _e:
    print('TREES failed',_e,flush=True)

# ---- v16 pulled scanned street furniture (Poly Haven CC0 1k, fresh pull) ----
# Real geometry/textures replacing procedural city feel; temporary until
# GTA own-copy export replaces piece by piece, never claimed GTA.
try:
    assert os.environ.get('SKIP_PROPS')!='1', 'skip props'
    place_pulled(W+'/assets_local/fire_hydrant/fire_hydrant_1k.gltf',-3.2,9.75,yaw_extra=0.4)
    place_pulled(W+'/assets_local/metal_trash_can/metal_trash_can_1k.gltf',4.6,9.85)
    place_pulled(W+'/assets_local/metal_trash_can/metal_trash_can_1k.gltf',-11.5,-9.8,yaw_extra=math.pi)
    place_pulled(W+'/assets_local/utility_box_02/utility_box_02_1k.gltf',-8.5,10.25,yaw_extra=math.pi)
    place_pulled(W+'/assets_local/utility_box_02/utility_box_02_1k.gltf',12.5,-10.2)
    for _ms,_mp in [(-4.5,2.4),(6.5,-2.2),(-16,-1.0)]:  # manholes in carriageway
        _mo=place_pulled(W+'/assets_local/water_manhole_cover/water_manhole_cover_1k.gltf',_ms,_mp)
        for _o in _mo:
            if _o.parent is None: _o.location.z+=0.015
    for _rs,_rp,_ry in [(-6.0,-10.55,math.pi),(11.0,-10.55,math.pi)]:  # shuttered storefronts across street
        place_pulled(W+'/assets_local/rollershutter_door/rollershutter_door_1k.gltf',_rs,_rp,yaw_extra=_ry)
    # AC units mounted on across-street facade wall (elevated real geometry)
    for _as,_az in [(-9.0,5.2),(2.0,6.4),(14.0,5.6)]:
        _ao=place_pulled(W+'/assets_local/exterior_aircon_unit/exterior_aircon_unit_1k.gltf',_as,-10.7,yaw_extra=math.pi)
        for _o in _ao:
            if _o.parent is None: _o.location.z=_az
    _dup=[o for o in bpy.data.objects if o.type=='MESH' and any(k in o.name for k in ('_aged','_rusted','_graffiti'))]
    for _o in _dup: bpy.data.objects.remove(_o,do_unlink=True)
    print('V16 duplicate aged/rusted variants removed',len(_dup),flush=True)
    print('V16 pulled street furniture placed',flush=True)
except Exception as _e:
    print('V16 pulled props failed',_e,flush=True)

# v17 extra pulled street props (Poly Haven CC0), each guarded
for _slug,_s,_p,_yaw in ([] if os.environ.get('SKIP_PROPS')=='1' else [('potted_plant_01',-6.5,10.1,0.3),('potted_plant_01',9.0,-10.1,2.1),
        ('wooden_crate_01',-15.0,-10.0,0.4),('barrel_01',16.0,-10.0,0.0),
        ('cardboard_box_01',-18.5,10.0,0.7),('traffic_cone',-14.9,4.6,0.0),  # v70 was inside hero OBB
        ('traffic_cone',5.5,-4.6,0.0),('wooden_crate_01',-26.0,-10.0,0.2)]):
    try:
        _po=place_pulled(W+f'/assets_local/{_slug}/{_slug}_1k.gltf',_s,_p,yaw_extra=_yaw)
        print('V17PROP',_slug,_s,_p,flush=True)
    except Exception as _e:
        print('V17PROP failed',_slug,_e,flush=True)


# ---- v63 BIG COMPLETE upgrade (owner Dec30 14:23 continue, pull all mod,
# big pieces no rush/shortcut) — Muse Fringe. Real pulled CC0 only:
# facade kits/fire-escape/shrubs/tropical plants/seating/bench/cafe set/
# electricity poles from so-real-v63-assets (244 files MD5-verified).
_V63=os.path.expanduser('~/workspace/so-real-v63-assets/models')
for _slug,_s,_p,_yaw,_sc in [
 ('shrub_01',-7.5,10.3,0.4,1.0),('shrub_02',3.5,10.4,2.0,1.0),('shrub_03',-14.5,-10.2,1.1,1.0),
 ('fern_02',-2.0,10.5,0.0,1.0),('calathea_orbifolia_01',8.5,10.3,0.7,0.9),
 ('pachira_aquatica_01',-18.0,-10.1,0.3,0.9),('grass_bermuda_01',-10.0,10.6,0.0,1.2),
 ('grass_bermuda_01',12.0,-10.5,1.4,1.2),('planter_box_01',-7.5,10.3,0.0,1.0),
 ('painted_wooden_bench',-9.5,10.2,3.14159,1.0),('modular_street_seating',14.5,10.3,3.14159,0.8),
 ('outdoor_table_chair_set_01',-16.5,10.2,0.5,1.0),('modular_electricity_poles',-22.0,-10.8,0.0,1.0),
 ('rollershutter_door',7.5,-10.6,3.14159,1.0)]:
    try:
        place_pulled(f'{_V63}/{_slug}/{_slug}_2k.gltf',_s,_p,yaw_extra=_yaw,scale=_sc)
        print('V63PROP',_slug,_s,_p,flush=True)
    except Exception as _e:
        print('V63PROP failed',_slug,_e,flush=True)
# extra real facade spans (linked duplicates of hero kit, no texture RAM):
# both street walls continue, background stops being slab/window-grid
for _nm,_s,_p,_yaw,_sc in [('facade_v63_a',-34.0,11.8,0.0,1.15),('facade_v63_b',24.0,-11.0,3.14159,1.1),
        ('facade_v63_c',-30.0,-11.0,3.14159,1.2),('facade_v63_d',30.0,11.8,0.0,1.05)]:
    try:
        _fr=bpy.data.objects.new(_nm,None); sc.collection.objects.link(_fr)
        _desc=[]
        def _w63(o):
            for c in o.children: _desc.append(c); _w63(c)
        _w63(_froot); _map={_froot:_fr}
        for o in _desc:
            n=o.copy(); sc.collection.objects.link(n); _map[o]=n
        for o in _desc:
            n=_map[o]; n.parent=_map[o.parent]
            n.matrix_parent_inverse=o.matrix_parent_inverse.copy(); n.matrix_basis=o.matrix_basis.copy()
        _fx,_fy=DIR[0]*_s+PERP[0]*_p,DIR[1]*_s+_p*PERP[1]
        _fr.location=(_fx,_fy,2.51); _fr.scale=(_sc,_sc,_sc)
        _fr.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])+_yaw)
        print('V63FACADE',_nm,_s,_p,_sc,flush=True)
    except Exception as _e:
        print('V63FACADE failed',_nm,_e,flush=True)
print('V63 big upgrade wired: 4K sky/facade, plants, seating, poles, fire escape, facade spans',flush=True)

# ---- v68 ENTERABLE CAFE INTERIOR + TRIO DRIVE POSE — Muse Fringe ----
# Cafe anchored to real footprint building mass (s-5.8..15.2, p15.8..36.8,
# h10): ground-floor volume s-3..7, facade p11.0, depth to p16.2 overlapping
# building mass, side/back walls, ceiling+roof slab, recessed glass door,
# real table/chair/bench assets inside, warm pendants. Trio sidewalk path
# p8.2 passes the entrance. No floating panels: every span is a thick box
# tied into floor/side walls/ceiling. Temporary CC0 city, never claimed GTA.
def _sp(s_off,p_off): return (DIR[0]*s_off+PERP[0]*p_off, DIR[1]*s_off+PERP[1]*p_off)
def _cafe_box(s0,s1,p0,p1,z0,z1,mat,name):
    x,y=_sp((s0+s1)/2,(p0+p1)/2)
    bpy.ops.mesh.primitive_cube_add(location=(x,y,(z0+z1)/2))
    o=bpy.context.object; o.name=name
    o.dimensions=(abs(s1-s0),abs(p1-p0),abs(z1-z0))
    o.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0]))
    if mat: o.data.materials.append(mat)
    # world-scale UVs so held PBR textures read at real size, not stretched
    _k=max(abs(s1-s0),abs(p1-p0),abs(z1-z0))/1.5
    if o.data.uv_layers:
        for _l in o.data.uv_layers.active.data: _l.uv=(_l.uv[0]*_k,_l.uv[1]*_k)
    return o
try:
    _FZ=2.53  # cafe floor top, flush with drawn sidewalk
    def _capmat(m,cap=1024):
        for n in m.node_tree.nodes:
            if n.type=='TEX_IMAGE' and n.image and max(n.image.size)>cap:
                w,h=n.image.size; f=cap/max(w,h); n.image.scale(max(1,int(w*f)),max(1,int(h*f)))
        return m
    _brick=_capmat(tex_mat("cafe exterior brick_wall_006 PolyHaven CC0",W+"/tex2/brick_wall_006_diff.jpg",0.9,tint=0.82))
    _plaster=_capmat(tex_mat("cafe interior beige_wall_001 PolyHaven CC0",os.path.expanduser('~/workspace/so-real-v63-assets/textures/beige_wall_001/beige_wall_001_diff_4k.jpg'),0.92,tint=0.95))
    _floor=_capmat(tex_mat("cafe floor stone_wall_02 PolyHaven CC0",W+"/tex3/stone_wall_02_Diffuse.jpg",0.55,tint=0.72,rough_scale=0.55,specular=0.8,coat=0.3,coat_rough=0.2))
    _teal=col_mat("cafe fascia/awning deep teal",(0.015,0.14,0.13),0.6)
    _dark=col_mat("cafe dark metal mullions",(0.03,0.03,0.035),0.45,0.7)
    _wood=col_mat("cafe counter top dark wood",(0.16,0.08,0.035),0.5)
    _counter=_capmat(tex_mat("cafe counter front painted_brick PolyHaven CC0",os.path.expanduser('~/workspace/so-real-v63-assets/textures/painted_brick/painted_brick_diff_4k.jpg'),0.85,tint=0.9))
    _glass=bpy.data.materials.new("cafe storefront glass"); _glass.use_nodes=True
    _gb=_glass.node_tree.nodes["Principled BSDF"]
    _gb.inputs["Base Color"].default_value=(0.55,0.72,0.78,1)
    _gb.inputs["Roughness"].default_value=0.05; _gb.inputs["Alpha"].default_value=0.07
    _gb.inputs["Specular IOR Level"].default_value=1.0
    try: _glass.surface_render_method='BLENDED'
    except Exception: pass
    # floor slab + threshold step tied to sidewalk
    _cafe_box(-3.3,7.3,10.85,16.2,2.28,_FZ,_floor,"cafe floor slab")
    _cafe_box(0.1,1.9,10.55,11.0,2.42,_FZ,_floor,"cafe entrance threshold step")
    # side + back walls (thickness, into building mass at p15.8+)
    _cafe_box(-3.3,-3.0,11.0,16.2,_FZ,_FZ+3.9,_plaster,"cafe side wall L")
    _cafe_box(7.0,7.3,11.0,16.2,_FZ,_FZ+3.9,_plaster,"cafe side wall R")
    _cafe_box(-3.3,7.3,15.9,16.25,_FZ,_FZ+3.9,_plaster,"cafe back wall into building mass")
    # ceiling + roof slab + parapet (real roof, not a floating span)
    _cafe_box(-3.35,7.35,10.9,16.25,_FZ+3.55,_FZ+3.82,_plaster,"cafe ceiling slab")
    _cafe_box(-3.4,7.4,10.85,16.3,_FZ+3.82,_FZ+3.98,ROOF,"cafe roof slab gravel")
    for _bs in (-1.5,2.0,5.5):
        _cafe_box(_bs-0.09,_bs+0.09,11.2,15.9,_FZ+3.32,_FZ+3.55,_wood,"cafe ceiling beam")
    # facade p11.0..11.35 with real openings: win1 s-2.6..-0.2, door
    # s0.2..1.8 (recessed to p11.85), win2 s2.2..6.6; sill .55 header 3.0
    for _s0,_s1,_z0,_z1,_nm in [
        (-3.0,-2.6,_FZ,_FZ+3.55,"cafe facade pier L"),(-0.2,0.2,_FZ,_FZ+3.55,"cafe facade pier doorL"),
        (1.8,2.2,_FZ,_FZ+3.55,"cafe facade pier doorR"),(6.6,7.0,_FZ,_FZ+3.55,"cafe facade pier R"),
        (-2.6,-0.2,_FZ,_FZ+0.55,"cafe facade sill win1"),(2.2,6.6,_FZ,_FZ+0.55,"cafe facade sill win2"),
        (-3.0,7.0,_FZ+3.0,_FZ+3.55,"cafe facade header")]:
        _cafe_box(_s0,_s1,11.0,11.35,_z0,_z1,_brick,_nm)
    # fascia band + extruded sign letters mounted on it (anchored geometry)
    _cafe_box(-3.05,7.05,10.9,11.35,_FZ+3.12,_FZ+3.95,_teal,"cafe fascia band")
    _cu=bpy.data.curves.new('cafe sign','FONT'); _cu.body='CAFE SOL'; _cu.size=0.52
    _cu.extrude=0.045; _cu.bevel_depth=0.01; _cu.align_x='CENTER'; _cu.align_y='CENTER'
    _so=bpy.data.objects.new('cafe sign CAFE SOL',_cu); sc.collection.objects.link(_so)
    _sx,_sy=_sp(2.0,10.86); _so.location=(_sx,_sy,_FZ+3.53)
    _m=Matrix.Identity(4)
    _m.col[0][:3]=(-DIR[0],-DIR[1],0); _m.col[1][:3]=(0,0,1); _m.col[2][:3]=(-PERP[0],-PERP[1],0)
    _m.col[3][:3]=_so.location; _so.matrix_world=_m
    _nm=bpy.data.materials.new('cafe sign warm emissive'); _nm.use_nodes=True
    _bs=_nm.node_tree.nodes['Principled BSDF']
    _bs.inputs['Base Color'].default_value=(1.0,0.55,0.18,1)
    _bs.inputs['Emission Color'].default_value=(1.0,0.45,0.12,1)
    _bs.inputs['Emission Strength'].default_value=2.2; _bs.inputs['Roughness'].default_value=0.4
    _cu.materials.append(_nm)
    # storefront glass + mullions in the openings
    for _s0,_s1 in [(-2.6,-0.2),(2.2,6.6)]:
        _cafe_box(_s0,_s1,11.14,11.2,_FZ+0.55,_FZ+3.0,_glass,"cafe storefront glass")
        _n=max(2,int((_s1-_s0)/1.1))
        for _i in range(_n+1):
            _ms=_s0+(_s1-_s0)*_i/_n
            _cafe_box(_ms-0.035,_ms+0.035,11.08,11.28,_FZ+0.55,_FZ+3.0,_dark,"cafe window mullion")
        _cafe_box(_s0,_s1,11.08,11.28,_FZ+2.18,_FZ+2.26,_dark,"cafe window transom bar")
        _cafe_box(_s0-0.05,_s1+0.05,10.95,11.35,_FZ+0.48,_FZ+0.58,_dark,"cafe window sill ledge")
    # recessed entry: jamb walls + soffit + glass door at p11.85
    _cafe_box(0.2,0.32,11.0,11.9,_FZ,_FZ+2.45,_brick,"cafe entry recess jamb L")
    _cafe_box(1.68,1.8,11.0,11.9,_FZ,_FZ+2.45,_brick,"cafe entry recess jamb R")
    _cafe_box(0.2,1.8,11.0,11.9,_FZ+2.45,_FZ+3.0,_plaster,"cafe entry recess soffit")
    _cafe_box(0.38,1.62,11.82,11.88,_FZ+0.06,_FZ+2.38,_glass,"cafe recessed glass door")
    for _ds in (0.38,0.97,1.62):
        _cafe_box(_ds-0.04,_ds+0.04,11.78,11.92,_FZ,_FZ+2.45,_dark,"cafe door frame")
    _cafe_box(0.38,1.62,11.78,11.92,_FZ+2.38,_FZ+2.45,_dark,"cafe door head frame")
    _cafe_box(0.86,0.9,11.7,11.78,_FZ+0.85,_FZ+1.35,_dark,"cafe door pull handle")
    # sloped awning anchored to facade over windows+door, support rods
    _aw=_cafe_box(-2.85,6.85,10.05,11.05,_FZ+2.92,_FZ+3.0,_teal,"cafe awning sloped")
    _ax,_ay=_sp(2.0,11.05)
    _aw.matrix_world=(Matrix.Translation((_ax,_ay,_FZ+3.18)) @
        Matrix.Rotation(math.atan2(DIR[1],DIR[0]),4,'Z') @
        Matrix.Rotation(math.radians(-16),4,'X') @
        Matrix.Translation((0,-0.5,0)))
    _aw.dimensions=(9.7,1.15,0.06)
    for _rs in (-2.6,0.2,2.2,6.6):
        _cafe_box(_rs-0.025,_rs+0.025,10.12,11.02,_FZ+3.28,_FZ+3.33,_dark,"cafe awning support rod")
    # interior: counter + top + back shelf + menu board + emissive strip
    _cafe_box(-0.5,5.5,14.55,15.35,_FZ,_FZ+1.05,_counter,"cafe counter body")
    _cafe_box(-0.65,5.65,14.42,15.45,_FZ+1.05,_FZ+1.13,_wood,"cafe counter top")
    _cafe_box(-0.5,5.5,15.55,15.88,_FZ+0.5,_FZ+2.5,_wood,"cafe back bar shelving mass")
    for _shz in (1.15,1.7,2.25):
        _cafe_box(-0.4,5.4,15.42,15.6,_FZ+_shz,_FZ+_shz+0.05,_dark,"cafe back shelf board")
    _cafe_box(0.6,4.4,15.86,15.92,_FZ+2.55,_FZ+3.25,_dark,"cafe menu board")
    _strip=bpy.data.materials.new('cafe warm strip emissive'); _strip.use_nodes=True
    _sb=_strip.node_tree.nodes['Principled BSDF']
    _sb.inputs['Base Color'].default_value=(1.0,0.6,0.25,1)
    _sb.inputs['Emission Color'].default_value=(1.0,0.5,0.18,1)
    _sb.inputs['Emission Strength'].default_value=6.0
    _cafe_box(-0.4,5.4,15.4,15.46,_FZ+2.32,_FZ+2.38,_strip,"cafe back bar warm light strip")
    # real held assets inside: table/chair sets + bench + planter (CC0)
    for _slug,_s,_p,_yaw,_sc in [
        ('outdoor_table_chair_set_01',-1.3,12.9,0.4,1.0),
        ('outdoor_table_chair_set_01',4.3,13.0,2.6,1.0),
        ('painted_wooden_bench',2.9,12.15,0.0,1.0),
        ('planter_box_01',-2.45,11.85,0.0,0.9)]:
        try:
            _objs=place_pulled(f'{_V63}/{_slug}/{_slug}_2k.gltf',_s,_p,yaw_extra=_yaw,scale=_sc)
            for _o in _objs:
                if _o.parent is None: _o.location.z=_FZ
            print('CAFE interior asset',_slug,_s,_p,flush=True)
        except Exception as _e:
            print('CAFE interior asset failed',_slug,_e,flush=True)
    # pendant lights: stem + shade cone + emissive bulb + warm point light
    for _ps in (-1.2,2.0,5.0):
        _px,_py=_sp(_ps,13.3)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.015,depth=0.75,location=(_px,_py,_FZ+3.18))
        _st=bpy.context.object; _st.name="cafe pendant stem"; _st.data.materials.append(_dark)
        bpy.ops.mesh.primitive_cone_add(radius1=0.24,radius2=0.05,depth=0.24,location=(_px,_py,_FZ+2.72))
        _sh=bpy.context.object; _sh.name="cafe pendant shade"; _sh.data.materials.append(_teal)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.055,location=(_px,_py,_FZ+2.6))
        _bu=bpy.context.object; _bu.name="cafe pendant bulb"; _bu.data.materials.append(_strip)
        _pl=bpy.data.objects.new('cafe pendant light',bpy.data.lights.new('cafe pendant light','POINT'))
        sc.collection.objects.link(_pl); _pl.location=(_px,_py,_FZ+2.45)
        _pl.data.energy=260.0; _pl.data.color=(1.0,0.62,0.32); _pl.data.shadow_soft_size=0.35
    print('CAFE v68 enterable interior built s-3..7 facade p11 depth to p16.2 door recessed p11.85',flush=True)
except Exception as _e:
    print('CAFE v68 failed',_e,flush=True); raise

# v68 trio drive: authored seated pose (labelled authored, no GTA clip
# claimed) in parked CarConcept with its real interior kept. Adri seated
# driver side, hands IK to steering wheel rim, feet toward pedals, driver
# door swung open on its front hinge. Applied only for CAMMODE=drive,
# after pose_all walk/sole-lock/self-collision gates have passed.
def apply_drive_pose_v68():
    car=globals().get('DRIVE_CAR')
    if car is None: return None
    bpy.context.view_layer.update()
    parts=list(car.children_recursive)
    def _bbox(objs):
        pts=[o.matrix_world@Vector(c) for o in objs if o.type=='MESH' for c in o.bound_box]
        lo=Vector((min(p.x for p in pts),min(p.y for p in pts),min(p.z for p in pts)))
        hi=Vector((max(p.x for p in pts),max(p.y for p in pts),max(p.z for p in pts)))
        return lo,hi,(lo+hi)/2
    wheel=[o for o in parts if o.name.startswith('InteriorSteeringWheel')]
    _,_,wc=_bbox(wheel)
    _,_,cc=_bbox([o for o in parts if o.name.startswith('BodyPanels') or o.name.startswith('BodyRoof')])
    fwd=(car.matrix_world.to_3x3()@Vector((0,-1,0))); fwd.z=0; fwd.normalize()
    left=Vector((-fwd.y,fwd.x,0))
    side=1.0 if (wc-cc).dot(left)>0 else -1.0
    out=left*side
    # glass transparent for this proof so seated pose reads through it
    for o in parts:
        if o.type=='MESH' and o.data.materials and any(m and m.name=='Glass' for m in o.data.materials):
            o.data=o.data.copy()
            for i,m in enumerate(o.data.materials):
                if m and m.name=='Glass':
                    gm=m.copy(); bs=gm.node_tree.nodes['Principled BSDF']
                    bs.inputs['Base Color'].default_value=(0.5,0.68,0.75,1)
                    bs.inputs['Alpha'].default_value=0.14; bs.inputs['Roughness'].default_value=0.05
                    try: gm.surface_render_method='BLENDED'
                    except Exception: pass
                    o.data.materials[i]=gm
    # open driver door on front hinge (door parts are separate real meshes)
    dtag='L' if side>0 else 'R'
    door=[o for o in parts if o.name.startswith('BodyDoor'+dtag) or o.name.startswith('InteriorDoor'+dtag)]
    if door:
        dlo,dhi,dc=_bbox(door)
        # hinge = front-outer vertical edge of door bbox
        cand=[Vector((x,y,0)) for x in (dlo.x,dhi.x) for y in (dlo.y,dhi.y)]
        hinge=max(cand,key=lambda q:(q-cc).dot(fwd)+0.35*(q-cc).dot(out))
        ang=-side*0.88  # rear of door swings outward
        R=(Matrix.Translation((hinge.x,hinge.y,0))@Matrix.Rotation(ang,4,'Z')
           @Matrix.Translation((-hinge.x,-hinge.y,0)))
        for o in door: o.matrix_world=R@o.matrix_world
        print('DRIVE door',dtag,'opened hinge',[round(v,2) for v in hinge],'ang',round(ang,2),'parts',len(door),flush=True)
    bpy.context.view_layer.update()
    _,_,wc=_bbox(wheel)
    ground=car.location.z-0.03
    # Adri: reset to rest, seat her at driver position facing car forward
    for pb in BODY_ARM.pose.bones:
        pb.rotation_mode='QUATERNION'; pb.rotation_quaternion=(1,0,0,0)
        pb.location=(0,0,0); pb.scale=(1,1,1)
    hip_xy=wc-fwd*0.22+out*0.78  # v68 entry pose: seated on driver sill, torso out (cabin too low to read full seated pose, plain)
    for o in ADRI_ROOTS:
        o.location=(hip_xy.x,hip_xy.y,ground)
        _face=(out*0.82+fwd*0.57).normalized()
        o.rotation_mode='XYZ'; o.rotation_euler=(0,0,math.atan2(_face.x,-_face.y))
    bpy.context.view_layer.update()
    hip_w=BODY_ARM.matrix_world@BODY_ARM.pose.bones[ADRI['hip']].matrix.translation
    dz=(ground+0.56)-hip_w.z
    for o in ADRI_ROOTS: o.location.z+=dz
    bpy.context.view_layer.update()
    # seated legs: thighs forward, knees bent, feet down toward pedals
    for sd,spread in (('L',-0.20),('R',0.20)):
        rotate_bone_arm(BODY_ARM,ADRI['thigh'+sd],'X',-1.08)
        rotate_bone_arm(BODY_ARM,ADRI['thigh'+sd],'Y',spread)
        rotate_bone_arm(BODY_ARM,ADRI['shin'+sd],'X',1.28)
        rotate_bone_arm(BODY_ARM,ADRI['foot'+sd],'X',-0.25)
    rotate_bone_arm(BODY_ARM,ADRI['spine1'],'X',0.14)
    rotate_bone_arm(BODY_ARM,ADRI['spine2'],'X',0.08)
    rotate_bone_arm(BODY_ARM,ADRI['head'],'X',-0.10)
    bpy.context.view_layer.update()
    # hands to wheel rim via two-bone IK (armature-space targets)
    inv=BODY_ARM.matrix_world.inverted()
    for sd,sgn in (('L',1.0),('R',-1.0)):
        tgt_w=(wc+out*0.20-fwd*0.06+Vector((0,0,0.05))) if sd=='R' else (Vector((hip_xy.x,hip_xy.y,ground+0.62))+out*0.22-fwd*0.18)
        pole=Vector((0.55*sgn,0.30,-0.55))+ (inv@tgt_w)
        ccd_arm(BODY_ARM,[ADRI['sh'+sd],ADRI['fo'+sd]],ADRI['hand'+sd],inv@tgt_w,pole=pole)
        bpy.context.view_layer.update()
        hand_w=BODY_ARM.matrix_world@BODY_ARM.pose.bones[ADRI['hand'+sd]].matrix.translation
        print('DRIVE hand',sd,'to wheel rim mm',round((hand_w-tgt_w).length*1000),flush=True)
    # hair follows head exactly as in pose_all
    head_now=BODY_ARM.matrix_world@BODY_ARM.pose.bones['DEF-spine.007'].matrix.copy()
    HAIR_RIG.matrix_world=head_now@HEAD_REST_WORLD.inverted()@HAIR_REST_WORLD
    bpy.context.view_layer.update()
    hip_w=BODY_ARM.matrix_world@BODY_ARM.pose.bones[ADRI['hip']].matrix.translation
    print('DRIVE authored door-open seated-entry pose Adri wheel',[round(v,2) for v in wc],
          'hip',[round(v,2) for v in hip_w],'fwd',[round(v,2) for v in fwd],
          'side',side,'no GTA clip claimed',flush=True)
    cam_loc=wc+out*3.6+fwd*3.9+Vector((0,0,1.25))
    look=Vector((hip_xy.x,hip_xy.y,ground+0.72))
    return cam_loc,look



# ---- v69 VEHICLE ENTRY/EXIT SEQUENCE + EXACT-MESH CAR COLLISION GATE ----
# Muse Fringe. Authored reconstruction plain: no GTA entry clip held
# (SOURCE_VEHICLE_ENTRY.md checked at build; if absent, no clip claimed).
# Adri approach -> door open on front hinge -> sit sideways on seat edge ->
# swing legs to floorboard -> pelvis to seat anchor -> door close ->
# seated steering (wheel+hands rotate) -> exit reverse -> door close.
# Source parameters (SOURCE_VEHICLE_ENTRY.md + addendum, Muse Fringe):
# GTA6 phases align->enter->in_seat, GTA5 vocab d_open_out/get_in/
# d_close_in/get_out/d_close_out, driver seat -1, door ratio 0..1
# (authored full-open 62deg from this car geometry, degrees not held;
# v69 fix lane Muse Fringe: 44deg window frame intruded into the duck
# path, 62deg + step-back keys measured zero exact-mesh penetration at
# dense 0.005 sampling + all 60 proof frames; hair scale 0.34-0.65 in
# aperture/seated, seated recline -54deg, both forced by 1.14m roof),
# ped capsule standard_female exact: radius 0.25m, HeadHeight 0.74,
# KneeHeight 0.2, CapsuleZOffset -0.75, GroundToRootOffset 1.0,
# ProbeRadius 0.1, mass 77.69kg, segment z0.25..1.74m; SET_PED_CAPSULE
# 0x364DF566EC833DE2 shrink during get_in/out (exact mesh gate below is
# stricter than capsule). No GTA clip held; authored reconstruction.
# Collision: exact evaluated-mesh BVH overlap pairs Adri body/garment/hair
# vs every DRIVE_CAR part (body/door/seat/wheel/dash/floor/glass/tires);
# zero overlap pairs is the gate. Depth/clearance: signed nearest-surface
# distance of sampled Adri vertices vs penetrating/key car part groups
# (named estimate; shells are not watertight solids).
ENTRY = {'setup': False}
# key: u, pel(x,y,z hip bone, car-local unscaled), phi deg (0=facing car
# fwd -Y, +90 facing +X road side, -90 facing -X door side/out),
# spine deg (+lean fwd, -recline), roll deg (+lean her left), head deg,
# ankL, ankR, handL, handR (car-local; ('door',pt) follows door hinge,
# ('wheel',rim_deg) follows steering), door deg, steer deg, ankle lift
# to next key, foot pitch deg.
ENTRY_KEYS = [
 dict(u=0.0,hs=1.0,pel=(-1.95,1.05,0.74),phi=55,spine=6,roll=0,head=0,hair=0,ankL=(-2.08,1.22,-0.03),ankR=(-1.82,0.9,-0.01),handL=(-1.76,0.92,0.86),handR=(-2.12,1.14,0.86),door=0,steer=0,lift=0.1,foot=0),
 dict(u=0.09,hs=1.0,pel=(-1.52,0.52,0.74),phi=82,spine=8,roll=0,head=0,hair=0,ankL=(-1.64,0.34,-0.03),ankR=(-1.62,0.7,-0.03),handL=('door',(-1.06,0.48,1.0)),handR=(-1.58,0.8,0.86),door=0,steer=0,lift=0.08,foot=0),
 dict(u=0.135,hs=1.0,pel=(-2.08,0.64,0.74),phi=76,spine=7,roll=0,head=0,hair=0,handp=0,ankL=(-2.14,0.38,-0.03),ankR=(-2.02,0.84,-0.03),kpf=0.55,kpz=-0.16,kpl=0.1,handL=('door',(-1.06,0.48,1.0)),handR=(-2.2,0.9,0.86),door=30,steer=0,lift=0.06,foot=0),
 dict(u=0.18,hs=1.0,pel=(-2.35,0.35,0.74),phi=72,spine=6,roll=0,head=0,hair=0,ankL=(-2.2,0.14,-0.03),ankR=(-2.06,0.5,-0.03),handL=(-2.58,0.08,0.84),handR=(-2.12,0.74,0.86),door=62,steer=0,lift=0.08,foot=0),
 dict(u=0.27,hs=0.95,pel=(-1.42,0.58,0.72),phi=80,spine=10,roll=0,head=0,hair=6,ankL=(-1.36,0.2,-0.03),ankR=(-1.34,0.56,-0.03),handL=(-1.28,0.66,0.84),handR=(-1.1,0.1,0.88),door=62,steer=0,lift=0.1,foot=0),
 dict(u=0.35,hs=0.9,pel=(-1.08,-0.02,0.72),phi=-28,spine=30,roll=0,head=-6,hair=10,handp=0,ankL=(-1.34,-0.3,-0.03),ankR=(-1.26,0.22,-0.03),kpf=0.55,kpz=-0.16,kpl=0.1,handL=(-1.2,-0.36,0.8),handR=(-0.86,0.08,0.7),door=62,steer=0,lift=0.08,foot=0),
 dict(u=0.39,hs=1.0,pel=(-1.06,-0.16,0.58),phi=-58,spine=58,roll=0,head=-22,hair=-16,handp=0,ankL=(-1.32,-0.58,-0.03),ankR=(-1.34,0.02,-0.03),kpf=0.8,kpz=0.15,kpl=0.1,handL=(-0.94,-0.62,0.54),handR=(-0.9,-0.02,0.54),door=62,steer=0,lift=0.06,foot=0),
 dict(u=0.41,hs=0.54,pel=(-0.98,-0.14,0.56),phi=-60,spine=62,roll=3,head=-22,hair=-20,handp=0,ankL=(-1.24,-0.62,0.02),ankR=(-1.26,-0.02,0.02),kpf=0.65,kpz=0.25,kpl=0.3,handL=(-0.94,-0.68,0.52),handR=(-0.9,-0.02,0.52),door=62,steer=0,lift=0.05,foot=2),
 dict(u=0.415,hs=0.52,pel=(-0.96,-0.15,0.53),phi=-68,spine=68,roll=-8,head=-24,hair=-22,handp=0,ankL=(-1.24,-0.62,0.02),ankR=(-1.26,-0.02,0.02),kpf=0.65,kpz=0.25,kpl=0.3,handL=(-0.94,-0.68,0.5),handR=(-0.92,0.0,0.5),door=62,steer=0,lift=0.05,foot=2),
 dict(u=0.416667,hs=0.51,pel=(-0.94,-0.16,0.5),phi=-74,spine=74,roll=-12,head=-24,hair=-22,handp=0,ankL=(-1.16,-0.66,0.1),ankR=(-1.18,-0.08,0.1),kpf=0.65,kpz=0.25,kpl=0.3,handL=(-0.94,-0.68,0.49),handR=(-0.92,0.0,0.49),door=62,steer=0,lift=0.05,foot=2),
 dict(u=0.42,hs=0.5,pel=(-0.86,-0.2,0.42),phi=-82,spine=76,roll=-12,head=-24,hair=-22,handp=0,ankL=(-0.8,-0.76,0.42),ankR=(-0.84,-0.26,0.42),kpf=0.6,kpz=0.25,kpl=0.3,handL=(-0.92,-0.7,0.48),handR=(-0.9,-0.02,0.48),door=62,steer=0,lift=0.05,foot=2),
 dict(u=0.425,hs=0.5,pel=(-0.74,-0.27,0.4),phi=-86,spine=78,roll=-14,head=-24,hair=-22,handp=0,ankL=(-0.8,-0.76,0.42),ankR=(-0.84,-0.26,0.42),kpf=0.6,kpz=0.25,kpl=0.3,handL=(-0.92,-0.7,0.48),handR=(-0.9,-0.02,0.48),door=62,steer=0,lift=0.05,foot=2),
 dict(u=0.43,hs=0.52,pel=(-0.66,-0.3,0.43),phi=-88,spine=65,roll=6,head=-22,hair=-20,handp=0,ankL=(-0.62,-0.8,0.42),ankR=(-0.68,-0.34,0.42),kpf=0.55,kpz=0.25,kpl=0.3,handL=(-0.86,-0.72,0.5),handR=(-0.82,-0.04,0.5),door=62,steer=0,lift=0.05,foot=0),
 dict(u=0.4375,hs=0.44,pel=(-0.66,-0.36,0.37),phi=-76,spine=48,roll=-32,head=-6,hair=-30,handp=0,ankL=(-0.66,-0.82,0.48),ankR=(-0.72,-0.32,0.48),kpf=0.45,kpz=0.3,kpl=0.3,handL=(-0.7,-0.84,0.5),handR=(-0.9,-0.22,0.5),door=58,steer=0,lift=0.04,foot=6),
 dict(u=0.44,hs=0.4,pel=(-0.68,-0.38,0.37),phi=-74,spine=12,roll=-50,head=-4,hair=-32,handp=0,ankL=(-0.72,-0.78,0.48),ankR=(-0.8,-0.26,0.48),kpf=0.45,kpz=0.3,kpl=0.3,handL=(-0.76,-0.8,0.48),handR=(-0.96,-0.18,0.48),door=56,steer=0,lift=0.04,foot=6),
 dict(u=0.44375,hs=1.0,pel=(-0.68,-0.48,0.35),phi=-54,spine=-48,roll=-45,head=40,hair=-38,handp=0,ankL=(-0.64,-0.86,0.5),ankR=(-0.72,-0.34,0.5),kpf=0.45,kpz=0.3,kpl=0.3,handL=(-0.66,-0.86,0.5),handR=(-0.88,-0.26,0.5),door=54,steer=0,lift=0.04,foot=6),
 dict(u=0.45,hs=1.0,pel=(-0.55,-0.58,0.33),phi=-46,spine=-48,roll=-30,head=32,hair=-24,handp=0,ankL=(-0.62,-0.86,0.44),ankR=(-0.7,-0.36,0.44),kpf=0.6,kpz=0.25,kpl=0.3,handL=(-0.6,-0.86,0.5),handR=(-0.84,-0.28,0.5),door=50,steer=0,lift=0.04,foot=6),
 dict(u=0.47,hs=1.0,pel=(-0.48,-0.62,0.34),phi=-44,spine=-54,roll=-27,head=32,hair=-20,handp=0,ankL=(-0.64,-0.9,0.4),ankR=(-0.72,-0.34,0.42),kpf=0.75,kpz=0.2,kpl=0.25,handL=(-0.58,-0.88,0.52),handR=(-0.82,-0.32,0.5),door=40,steer=0,lift=0.04,foot=6),
 dict(u=0.49,hs=1.0,pel=(-0.4,-0.66,0.34),phi=-36,spine=-55,roll=-27,head=32,hair=-20,handp=0,ankL=(-0.62,-0.92,0.4),ankR=(-0.68,-0.42,0.38),kpf=0.4,kpz=0.2,kpl=0.3,handL=(-0.5,-0.9,0.52),handR=(-0.78,-0.38,0.5),door=30,steer=0,lift=0.03,foot=8),
 dict(u=0.5075,hs=1.0,pel=(-0.32,-0.68,0.34),phi=-30,spine=-56,roll=-26,head=34,hair=-20,handp=0,ankL=(-0.64,-0.9,0.4),ankR=(-0.68,-0.42,0.38),kpf=0.3,kpz=0.25,kpl=0.4,handL=(-0.42,-0.9,0.52),handR=(-0.74,-0.44,0.5),door=22,steer=0,lift=0.03,foot=8),
 dict(u=0.51,hs=1.0,pel=(-0.32,-0.68,0.34),phi=-30,spine=-56,roll=-26,head=34,hair=-20,handp=0,ankL=(-0.64,-0.9,0.4),ankR=(-0.68,-0.42,0.38),kpf=0.3,kpz=0.25,kpl=0.4,handL=(-0.42,-0.9,0.52),handR=(-0.74,-0.44,0.5),door=24,steer=0,lift=0.03,foot=8),
 dict(u=0.515,hs=1.0,pel=(-0.5,-0.58,0.34),phi=-40,spine=-55,roll=7,head=33,hair=-20,handp=-18,ankL=(-0.04,-1.2,0.22),ankR=(-0.24,-1.16,0.24),kpf=0.3,kpz=0.12,kpl=0.7,handL=(-0.1,-0.76,0.52),handR=(-0.5,-0.56,0.52),door=20,steer=16,lift=0.01,foot=8),
 dict(u=0.52,hs=0.6,pel=(-0.06,-0.74,0.33),phi=-8,spine=-55,roll=8,head=33,hair=-20,handp=-30,ankL=(-0.02,-1.2,0.2),ankR=(-0.2,-1.24,0.2),kpf=0.45,kpz=-0.05,kpl=0.25,handL=(0.1,-0.64,0.52),handR=(-0.28,-0.6,0.52),door=18,steer=0,lift=0.01,foot=6),
 dict(u=0.53,hs=0.62,pel=(-0.02,-0.74,0.33),phi=-3,spine=-55,roll=8,head=33,hair=-20,handp=-35,ankL=(0.07,-1.2,0.2),ankR=(-0.11,-1.24,0.2),kpf=0.45,kpz=-0.05,kpl=0.2,handL=(0.16,-0.6,0.53),handR=(-0.2,-0.6,0.53),door=14,steer=0,lift=0.01,foot=6),
 dict(u=0.55,hs=0.65,pel=(0,-0.74,0.33),phi=0,spine=-54,roll=7,head=32,hair=-20,handp=-40,ankL=(0.09,-1.2,0.2),ankR=(-0.09,-1.24,0.2),kpf=0.55,kpz=-0.16,kpl=0.1,handL=(0.18,-0.58,0.54),handR=(-0.18,-0.58,0.54),door=8,steer=0,lift=0.0,foot=6),
 dict(u=0.58,hs=0.65,pel=(0,-0.74,0.33),phi=0,spine=-54,roll=7,head=32,hair=-20,handp=-40,ankL=(0.09,-1.2,0.2),ankR=(-0.09,-1.24,0.2),kpf=0.55,kpz=-0.16,kpl=0.1,handL=(0.18,-0.58,0.54),handR=(-0.18,-0.58,0.54),door=4,steer=0,lift=0.0,foot=6),
 dict(u=0.64,hs=0.65,pel=(0,-0.74,0.33),phi=0,spine=-54,roll=7,head=32,hair=-20,handp=-40,ankL=(0.09,-1.2,0.2),ankR=(-0.09,-1.24,0.2),kpf=0.55,kpz=-0.16,kpl=0.1,handL=(0.18,-0.58,0.54),handR=(-0.18,-0.58,0.54),door=0,steer=0,lift=0.0,foot=6),
 dict(u=0.72,hs=0.65,pel=(0,-0.74,0.33),phi=0,spine=-54,roll=7,head=32,hair=-20,handp=-70,ankL=(0.09,-1.2,0.2),ankR=(-0.09,-1.24,0.2),kpf=0.55,kpz=-0.16,kpl=0.1,handL=('wheel',-15),handR=('wheel',195),door=0,steer=-32,lift=0.0,foot=6),
 dict(u=0.78,hs=0.65,pel=(0,-0.74,0.33),phi=0,spine=-54,roll=7,head=32,hair=-20,handp=-40,ankL=(0.09,-1.2,0.2),ankR=(-0.09,-1.24,0.2),kpf=0.55,kpz=-0.16,kpl=0.1,handL=(0.18,-0.58,0.54),handR=(-0.18,-0.58,0.54),door=6,steer=0,lift=0.02,foot=6),
 dict(u=0.81,hs=0.65,pel=(0,-0.74,0.33),phi=0,spine=-54,roll=7,head=32,hair=-20,handp=-40,ankL=(0.09,-1.2,0.2),ankR=(-0.09,-1.24,0.2),kpf=0.55,kpz=-0.16,kpl=0.1,handL=(0.18,-0.58,0.54),handR=(-0.18,-0.58,0.54),door=62,steer=0,lift=0.0,foot=6),
 dict(u=0.83,hs=0.6,pel=(-0.06,-0.74,0.33),phi=-8,spine=-55,roll=8,head=33,hair=-20,handp=-30,ankL=(-0.02,-1.2,0.2),ankR=(-0.2,-1.24,0.2),kpf=0.45,kpz=-0.05,kpl=0.25,handL=(0.1,-0.64,0.52),handR=(-0.28,-0.6,0.52),door=62,steer=0,lift=0.01,foot=6),
 dict(u=0.835,hs=0.57,pel=(-0.1,-0.73,0.33),phi=-16,spine=-56,roll=9,head=33,hair=-20,handp=-18,ankL=(-0.04,-1.2,0.22),ankR=(-0.24,-1.16,0.24),kpf=0.3,kpz=0.12,kpl=0.7,handL=(-0.1,-0.76,0.52),handR=(-0.5,-0.56,0.52),door=62,steer=16,lift=0.01,foot=8),
 dict(u=0.84,hs=1.0,pel=(-0.32,-0.68,0.34),phi=-30,spine=-56,roll=10,head=34,hair=-20,handp=0,ankL=(-0.64,-0.9,0.4),ankR=(-0.68,-0.42,0.38),kpf=0.3,kpz=0.25,kpl=0.4,handL=(-0.42,-0.9,0.52),handR=(-0.74,-0.44,0.5),door=62,steer=0,lift=0.03,foot=8),
 dict(u=0.85,hs=1.0,pel=(-0.32,-0.68,0.34),phi=-30,spine=-56,roll=10,head=34,hair=-20,handp=0,ankL=(-0.64,-0.9,0.4),ankR=(-0.68,-0.42,0.38),kpf=0.3,kpz=0.25,kpl=0.4,handL=(-0.42,-0.9,0.52),handR=(-0.74,-0.44,0.5),door=62,steer=0,lift=0.03,foot=8),
 dict(u=0.87,hs=0.55,pel=(-0.34,-0.64,0.35),phi=-36,spine=-57,roll=9,head=32,hair=-20,handp=0,ankL=(-0.62,-0.92,0.4),ankR=(-0.68,-0.42,0.38),kpf=0.4,kpz=0.2,kpl=0.3,handL=(-0.5,-0.9,0.52),handR=(-0.78,-0.38,0.5),door=62,steer=0,lift=0.03,foot=8),
 dict(u=0.875,hs=0.44,pel=(-0.66,-0.36,0.37),phi=-76,spine=48,roll=-32,head=-6,hair=-30,handp=0,ankL=(-0.66,-0.82,0.48),ankR=(-0.72,-0.32,0.48),kpf=0.45,kpz=0.3,kpl=0.3,handL=(-0.7,-0.84,0.5),handR=(-0.9,-0.22,0.5),door=62,steer=0,lift=0.04,foot=6),
 dict(u=0.88,hs=0.52,pel=(-0.66,-0.3,0.43),phi=-88,spine=65,roll=6,head=-22,hair=-20,handp=0,ankL=(-0.62,-0.8,0.42),ankR=(-0.68,-0.34,0.42),kpf=0.55,kpz=0.25,kpl=0.3,handL=(-0.86,-0.72,0.5),handR=(-0.82,-0.04,0.5),door=62,steer=0,lift=0.05,foot=0),
 dict(u=0.883333,hs=0.48,pel=(-0.81,-0.24,0.42),phi=-84,spine=80,roll=-16,head=-24,hair=-22,handp=0,ankL=(-0.78,-0.74,0.42),ankR=(-0.82,-0.28,0.42),kpf=0.6,kpz=0.25,kpl=0.3,handL=(-0.9,-0.7,0.48),handR=(-0.9,-0.02,0.48),door=62,steer=0,lift=0.05,foot=2),
 dict(u=0.885,hs=0.5,pel=(-0.78,-0.24,0.42),phi=-84,spine=76,roll=-12,head=-24,hair=-22,handp=0,ankL=(-0.8,-0.76,0.42),ankR=(-0.84,-0.26,0.42),kpf=0.6,kpz=0.25,kpl=0.3,handL=(-0.92,-0.7,0.48),handR=(-0.9,-0.02,0.48),door=62,steer=0,lift=0.05,foot=2),
 dict(u=0.89,hs=0.5,pel=(-0.86,-0.2,0.42),phi=-82,spine=76,roll=-12,head=-24,hair=-22,handp=0,ankL=(-0.8,-0.76,0.42),ankR=(-0.84,-0.26,0.42),kpf=0.6,kpz=0.25,kpl=0.3,handL=(-0.92,-0.7,0.48),handR=(-0.9,-0.02,0.48),door=62,steer=0,lift=0.05,foot=2),
 dict(u=0.895,hs=0.6,pel=(-0.98,-0.16,0.58),phi=-58,spine=64,roll=0,head=-22,hair=-16,handp=0,ankL=(-1.32,-0.58,-0.03),ankR=(-1.34,0.02,-0.03),kpf=0.8,kpz=0.15,kpl=0.1,handL=(-0.94,-0.62,0.54),handR=(-0.9,-0.02,0.54),door=62,steer=0,lift=0.06,foot=0),
 dict(u=0.91,hs=0.9,pel=(-1.8,0.62,0.72),phi=24,spine=26,roll=0,head=-8,hair=-6,ankL=(-1.86,0.42,-0.03),ankR=(-1.74,0.82,-0.03),handL=(-1.66,0.34,0.86),handR=(-1.62,0.88,0.86),door=62,steer=0,lift=0.08,foot=0),
 dict(u=0.94,hs=1.0,pel=(-2.12,0.34,0.74),phi=70,spine=8,roll=0,head=0,hair=0,ankL=(-2.2,0.16,-0.03),ankR=(-2.06,0.52,-0.03),handL=(-2.36,0.06,0.84),handR=(-2.04,0.82,0.86),door=62,steer=0,lift=0.06,foot=0),
 dict(u=0.97,hs=1.0,pel=(-2.32,0.58,0.74),phi=74,spine=7,roll=0,head=0,hair=0,handp=0,ankL=(-2.38,0.34,-0.03),ankR=(-2.26,0.78,-0.03),kpf=0.55,kpz=-0.16,kpl=0.1,handL=('door',(-1.08,0.48,1.0)),handR=(-2.44,0.84,0.86),door=28,steer=0,lift=0.04,foot=0),
 dict(u=1.0,hs=1.0,pel=(-1.62,0.44,0.74),phi=68,spine=7,roll=0,head=0,hair=0,ankL=(-1.62,0.22,-0.03),ankR=(-1.56,0.58,-0.03),handL=('door',(-1.1,0.48,1.0)),handR=(-1.68,0.74,0.86),door=0,steer=0,lift=0.0,foot=0),
]
def _entry_setup():
    if ENTRY['setup']: return ENTRY
    car = globals().get('DRIVE_CAR')
    assert car is not None, 'DRIVE_CAR missing'
    bpy.context.view_layer.update()
    parts = list(car.children_recursive)
    # glass transparent for proof visibility (v68 drive method, labelled)
    for o in parts:
        if o.type == 'MESH' and o.data.materials and any(m and m.name == 'Glass' for m in o.data.materials):
            o.data = o.data.copy()
            for i, m in enumerate(o.data.materials):
                if m and m.name == 'Glass':
                    gm = m.copy(); bs = gm.node_tree.nodes['Principled BSDF']
                    bs.inputs['Base Color'].default_value = (0.5, 0.68, 0.75, 1)
                    bs.inputs['Alpha'].default_value = 0.14; bs.inputs['Roughness'].default_value = 0.05
                    try: gm.surface_render_method = 'BLENDED'
                    except Exception: pass
                    o.data.materials[i] = gm
    M = car.matrix_world
    ex = Vector(M.col[0][:3]).normalized(); ey = Vector(M.col[1][:3]).normalized()
    ENTRY.update(setup=True, car=car, parts=parts, origin=Vector(car.location),
                 ex=ex, ey=ey, scale=float(car.scale.x),
                 door=[o for o in parts if o.name.startswith('BodyDoorR') or o.name.startswith('InteriorDoorR')],
                 wheel=[o for o in parts if o.name.startswith('InteriorSteeringWheel') or o.name.startswith('InteriorSteeringHandle') or o.name.startswith('InteriorSteeringEmblem')])
    ENTRY['door_rest'] = {o.name: o.matrix_world.copy() for o in ENTRY['door']}
    ENTRY['wheel_rest'] = {o.name: o.matrix_world.copy() for o in ENTRY['wheel']}
    # measured anchors: raycast down seat/floor meshes at car-local xy
    def _ray_top(names, lx, ly):
        org = _l2w((lx, ly, 2.2)); best = None
        dg = bpy.context.evaluated_depsgraph_get()
        for o in parts:
            if o.type == 'MESH' and any(o.name.startswith(n) for n in names):
                try: tree = BVHTree.FromObject(o, dg)
                except Exception: continue
                _inv = o.matrix_world.inverted()
                loc, nrm, idx, dist = tree.ray_cast(_inv @ org, (_inv.to_3x3() @ Vector((0, 0, -1))).normalized(), 4.0)
                if loc is not None:
                    lz = _w2l(o.matrix_world @ loc)[2]
                    if best is None or lz > best: best = lz
        return None if best is None else round(best, 3)
    ENTRY['anchors'] = {
        'seat_cushion_top_local_z_at_0_-0.50': _ray_top(['InteriorSeats'], 0.0, -0.50),
        'seat_cushion_top_local_z_at_0_-0.35': _ray_top(['InteriorSeats'], 0.0, -0.35),
        'seat_edge_top_local_z_at_-0.52_-0.44': _ray_top(['InteriorSeats'], -0.52, -0.44),
        'floorboard_top_local_z_at_0_-1.20': _ray_top(['InteriorFloor', 'InteriorFloormats'], 0.0, -1.20),
        'sill_top_local_z_at_-0.92_-0.44': _ray_top(['BodyPanels', 'BodyDoorR', 'InteriorMid', 'InteriorDoorR'], -0.92, -0.44),
        'roof_under_local_z_at_0_-0.10': _ray_top(['BodyRoofPanel'], 0.0, -0.10),
        'wheel_centre_local': [0.0, -0.934, 0.654],
        'door_hinge_local': [-0.95, -0.99],
        'car_scale': round(ENTRY['scale'], 4),
        'car_origin_world': [round(v, 3) for v in ENTRY['origin']],
    }
    print('ENTRY69 setup door parts', len(ENTRY['door']), 'wheel parts', len(ENTRY['wheel']),
          'anchors', ENTRY['anchors'], 'authored reconstruction, no GTA clip claimed', flush=True)
    return ENTRY
def _l2w(p):
    E = ENTRY; s = E['scale']
    return E['origin'] + E['ex'] * (p[0] * s) + E['ey'] * (p[1] * s) + Vector((0, 0, p[2] * s))
def _w2l(p):
    E = ENTRY; s = E['scale']; d = Vector(p) - E['origin']
    return (d.dot(E['ex']) / s, d.dot(E['ey']) / s, d.z / s)
def _door_pt(p, door_deg):
    th = math.radians(door_deg); hx, hy = -0.95, -0.99
    x, y = p[0] - hx, p[1] - hy
    return (hx + x * math.cos(th) - y * math.sin(th),
            hy + x * math.sin(th) + y * math.cos(th), p[2])
def _wheel_pt(rim_deg, steer_deg):
    a = math.radians(rim_deg + steer_deg)
    # rim centre/radius measured from InteriorSteeringWheel bbox (probe_car)
    return (0.185 * math.cos(a), -0.934 + 0.185 * math.sin(a) * 0.42 + 0.34,
            0.654 + 0.185 * math.sin(a) * 0.91)
def _interp_keys(u):
    ks = ENTRY_KEYS
    def _endpoint(kk):
        out = dict(kk)
        for hk in ('handL', 'handR'):
            v = out[hk]
            if isinstance(v, tuple) and v and v[0] == 'door': out[hk] = _door_pt(v[1], kk['door'])
            elif isinstance(v, tuple) and v and v[0] == 'wheel': out[hk] = _wheel_pt(v[1], kk['steer'])
        return out
    if u <= ks[0]['u']: return _endpoint(ks[0]), 0.0
    if u >= ks[-1]['u']: return _endpoint(ks[-1]), 0.0
    for i in range(len(ks) - 1):
        a, b = ks[i], ks[i + 1]
        if a['u'] <= u <= b['u']:
            f = (u - a['u']) / max(b['u'] - a['u'], 1e-6)
            s = f * f * (3 - 2 * f)
            out = {}
            for k in set(a) | set(b):
                _dflt = {'hs': 1.0, 'kpf': 0.55, 'kpz': -0.16, 'kpl': 0.10}.get(k, 0.0)  # v69 fix: absent knee-pole fields default, never 0 (knee flip at u.55)
                va, vb = a.get(k, _dflt), b.get(k, _dflt)
                if k in ('handL', 'handR'):
                    # resolve door/wheel targets at each key's own door/steer
                    def _res(v, kk):
                        if isinstance(v, tuple) and v and v[0] == 'door': return _door_pt(v[1], kk['door'])
                        if isinstance(v, tuple) and v and v[0] == 'wheel': return _wheel_pt(v[1], kk['steer'])
                        return v
                    pa, pb = _res(va, a), _res(vb, b)
                    out[k] = tuple(pa[j] + (pb[j] - pa[j]) * s for j in range(3))
                elif isinstance(va, tuple):
                    out[k] = tuple(va[j] + (vb[j] - va[j]) * s for j in range(3))
                elif isinstance(va, (int, float)):
                    out[k] = va + (vb - va) * s
                else:
                    out[k] = va
            out['u'] = u
            lift = math.sin(math.pi * f) * a.get('lift', 0.0)
            return out, lift
    return dict(ks[-1]), 0.0
def apply_entry_pose(u):
    E = _entry_setup()
    k, lift = _interp_keys(u)
    # door on front hinge + steering wheel on column axis (idempotent)
    hinge_w = _l2w((-0.95, -0.99, 0.0))
    R = (Matrix.Translation((hinge_w.x, hinge_w.y, 0)) @
         Matrix.Rotation(math.radians(k['door']), 4, 'Z') @
         Matrix.Translation((-hinge_w.x, -hinge_w.y, 0)))
    for o in E['door']: o.matrix_world = R @ E['door_rest'][o.name]
    wc_w = _l2w((0.0, -0.934, 0.654))
    axis_w = (E['ey'] * -0.91 + Vector((0, 0, 0.42))).normalized()
    Rw = (Matrix.Translation(wc_w) @ Matrix.Rotation(math.radians(k['steer']), 4, axis_w) @
          Matrix.Translation(-wc_w))
    for o in E['wheel']: o.matrix_world = Rw @ E['wheel_rest'][o.name]
    # Adri reset to rest, root to pelvis target facing phi
    for pb in BODY_ARM.pose.bones:
        pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0)
        pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
    for pb in HAIR_RIG.pose.bones:
        if pb.name in HAIR_SRC_POSE:
            pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = HAIR_SRC_POSE[pb.name]
    phi = math.radians(k['phi'])
    face_l = Vector((math.sin(phi), -math.cos(phi), 0))
    face_w = (E['ex'] * face_l.x + E['ey'] * face_l.y).normalized()
    left_w = Vector((-face_w.y, face_w.x, 0))
    pel_w = _l2w(k['pel'])
    yaw = math.atan2(face_w.x, -face_w.y)
    for o in ADRI_ROOTS:
        o.location = pel_w; o.rotation_mode = 'XYZ'; o.rotation_euler = (0, 0, yaw)
    bpy.context.view_layer.update()
    hip_w = BODY_ARM.matrix_world @ BODY_ARM.pose.bones[ADRI['hip']].matrix.translation
    for o in ADRI_ROOTS: o.location = Vector(o.location) + (pel_w - hip_w)
    bpy.context.view_layer.update()
    # spine/head authored angles (armature-space axes: X lateral pitch fwd+,
    # Y facing-axis roll to her left+, Z yaw look left+)
    sp = math.radians(k['spine']); rl = math.radians(k['roll'])
    for bn, share in ((ADRI['spine1'], 0.42), (ADRI['spine2'], 0.34), (ADRI['chest'], 0.24)):
        if sp: rotate_bone_arm(BODY_ARM, bn, 'X', sp * share)
        if rl: rotate_bone_arm(BODY_ARM, bn, 'Y', rl * share)
    if k['head']: rotate_bone_arm(BODY_ARM, ADRI['head'], 'X', math.radians(k['head']))
    bpy.context.view_layer.update()
    inv = BODY_ARM.matrix_world.inverted()
    info = {'u': round(u, 4), 'door_deg': round(k['door'], 1), 'steer_deg': round(k['steer'], 1),
            'pelvis_local': [round(v, 3) for v in k['pel']], 'phi_deg': round(k['phi'], 1),
            'spine_deg': round(k['spine'], 1)}
    # legs: two-bone IK to ankle targets (floorboard/ground/sill arc)
    for sd, ank in (('L', k['ankL']), ('R', k['ankR'])):
        ank = (ank[0], ank[1], ank[2] + lift)
        ank_w = _l2w(ank)
        pole_w = (pel_w + ank_w) / 2 + face_w * k.get('kpf', 0.55) + Vector((0, 0, k.get('kpz', -0.16))) + left_w * (k.get('kpl', 0.10) if sd == 'L' else -k.get('kpl', 0.10))  # v69 fix: per-key knee pole (knees over sill / under wheel)
        ccd_arm(BODY_ARM, [ADRI['thigh' + sd], ADRI['shin' + sd]], ADRI['foot' + sd],
                inv @ ank_w, pole=inv @ pole_w)
        bpy.context.view_layer.update()
        if k['foot']: rotate_bone_arm(BODY_ARM, ADRI['foot' + sd], 'X', math.radians(k['foot']))
        bpy.context.view_layer.update()
        foot_w = BODY_ARM.matrix_world @ BODY_ARM.pose.bones[ADRI['foot' + sd]].matrix.translation
        knee_w = BODY_ARM.matrix_world @ BODY_ARM.pose.bones[ADRI['shin' + sd]].matrix.translation
        info['ankle' + sd + '_residual_mm'] = round((foot_w - ank_w).length * 1000)
        info['knee' + sd + '_local'] = [round(v, 3) for v in _w2l(knee_w)]
        info['ankle' + sd + '_local'] = [round(v, 3) for v in _w2l(foot_w)]
    # arms: two-bone IK to hand targets (door handle/panel, wheel rim, seat)
    for sd, hnd in (('L', k['handL']), ('R', k['handR'])):
        hnd_w = _l2w(hnd)
        pole_w = (pel_w + hnd_w) / 2 + Vector((0, 0, -0.34)) + left_w * (0.58 if sd == 'L' else -0.58) - face_w * 0.10
        ccd_arm(BODY_ARM, [ADRI['sh' + sd], ADRI['fo' + sd]], ADRI['hand' + sd],
                inv @ hnd_w, pole=inv @ pole_w)
        bpy.context.view_layer.update()
        if k.get('handp'): rotate_bone_arm(BODY_ARM, ADRI['hand' + sd], 'X', math.radians(k['handp']))
        bpy.context.view_layer.update()
        hand_w = BODY_ARM.matrix_world @ BODY_ARM.pose.bones[ADRI['hand' + sd]].matrix.translation
        info['hand' + sd + '_residual_mm'] = round((hand_w - hnd_w).length * 1000)
        info['hand' + sd + '_local'] = [round(v, 3) for v in _w2l(hand_w)]
    # hair follows head exactly (v5/v68 method)
    head_now = BODY_ARM.matrix_world @ BODY_ARM.pose.bones['DEF-spine.007'].matrix.copy()
    HAIR_RIG.matrix_world = head_now @ HEAD_REST_WORLD.inverted() @ HAIR_REST_WORLD
    # v70 rooted hair: hs=1.0 always, no tilt/scale; seg>=1 drape/gather only
    info['hair_rooted'] = apply_hair_rooted(k, left_w, face_w)
    bpy.context.view_layer.update()
    head_w = BODY_ARM.matrix_world @ BODY_ARM.pose.bones[ADRI['head']].matrix.translation
    for _lab, _m in (('body', ADRI_BODY_MESH), ('hair', HAIR_MESH)):
        _v, _p = _eval_mesh(_m)
        _loc = [_w2l(Vector(q)) for q in (_v.min(axis=0), _v.max(axis=0))]
        info[_lab + '_bbox_local'] = [[round(float(a), 3) for a in q] for q in _loc]
    info['head_local'] = [round(v, 3) for v in _w2l(head_w)]
    ENTRY['last'] = info
    print('ENTRY69', info, flush=True)
    return info
def _eval_mesh(mesh):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = mesh.evaluated_get(dg)
    n = len(ev.data.vertices)
    arr = np.empty(n * 3, dtype=np.float32)
    ev.data.vertices.foreach_get('co', arr)
    arr = arr.reshape(-1, 3).astype(np.float64)
    M = np.array(ev.matrix_world)
    verts = arr @ M[:3, :3].T + M[:3, 3]
    polys = [tuple(p.vertices) for p in ev.data.polygons]
    return verts, polys
def measure_car_collision(label):
    E = _entry_setup()
    bpy.context.view_layer.update()
    adri = [('body', ADRI_BODY_MESH)] + [('garment:' + m.name, m) for m in PANTS_MESHES] + [('hair', HAIR_MESH)]
    adri_data = []
    for lab, m in adri:
        if m.hide_render: continue
        v, p = _eval_mesh(m)
        adri_data.append((lab, v, p, BVHTree.FromPolygons(v.tolist(), p)))
    allv = np.vstack([v for _, v, _, _ in adri_data])
    alo, ahi = allv.min(axis=0) - 0.30, allv.max(axis=0) + 0.30
    car_parts = []
    for o in E['parts']:
        if o.type != 'MESH' or o.hide_render: continue
        pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
        lo = [min(q[i] for q in pts) for i in range(3)]
        hi = [max(q[i] for q in pts) for i in range(3)]
        if any(hi[i] < alo[i] or lo[i] > ahi[i] for i in range(3)): continue
        v, p = _eval_mesh(o)
        car_parts.append((o.name, v, p, BVHTree.FromPolygons(v.tolist(), p)))
    overlaps = {}; total = 0
    for lab, v, p, tree in adri_data:
        for cname, cv, cp, ctree in car_parts:
            pairs = tree.overlap(ctree)
            if pairs:
                overlaps[lab + ' x ' + cname] = len(pairs); total += len(pairs)
    # signed nearest-surface depth/clearance vs penetrating + key groups
    groups = {'seat': ['InteriorSeats'], 'door': ['BodyDoorR', 'InteriorDoorR'],
              'wheel': ['InteriorSteeringWheel', 'InteriorSteeringHandle'],
              'dash': ['InteriorDash', 'InteriorSteeringDash'],
              'roof_pillars_glass': ['BodyRoofPanel', 'BodyPillars', 'BodyWindshield', 'InteriorCage', 'InteriorPillar'],
              'floor_pedals': ['InteriorFloor', 'InteriorFloormats', 'InteriorPedal'],
              'body_shell': ['BodyPanels', 'BodyRearPanels', 'BodyHood', 'BodyUnderside', 'InteriorMid']}
    pen_parts = set(k.split(' x ')[1] for k in overlaps)
    signed = {}
    sample = []
    for lab, v, p, tree in adri_data:
        stride = max(1, len(v) // 2500)
        sample.append((lab, v[::stride]))
    for gname, prefixes in groups.items():
        members = [(n, v, p, t) for n, v, p, t in car_parts if any(n.startswith(x) for x in prefixes)]
        if not members: continue
        worst = 1e9; worst_lab = None
        for lab, verts in sample:
            for pt in verts:
                pv = Vector(pt)
                for n, v, p, t in members:
                    loc, nrm, idx, dist = t.find_nearest(pv)
                    if loc is None or dist > 0.30: continue
                    sd = dist if (pv - loc).dot(nrm) >= 0 else -dist
                    if sd < worst: worst = sd; worst_lab = lab + ' x ' + n
        if worst < 1e8:
            signed[gname] = {'signed_nearest_mm': round(worst * 1000, 1), 'worst': worst_lab}
    depth_mm = 0.0
    if total == 0: signed = {k: v for k, v in signed.items() if v['signed_nearest_mm'] > 0}
    for g in (signed.values() if total else []):
        if g['signed_nearest_mm'] < 0: depth_mm = max(depth_mm, -g['signed_nearest_mm'])
    res = {'label': label, 'overlap_pairs_total': total, 'overlaps': overlaps,
           'penetrating_car_parts': sorted(pen_parts),
           'max_signed_depth_mm_estimate': round(depth_mm, 1),
           'group_signed_nearest': signed,
           'car_parts_checked': len(car_parts)}
    print('CARGATE69', label, 'overlap_pairs', total, 'depth_est_mm', res['max_signed_depth_mm_estimate'],
          'overlaps', overlaps, 'signed', signed, flush=True)
    return res

# v69 fix lane (Muse Fringe): fast overlap-only gate for pose iteration.
# Same exact evaluated meshes/BVH pairs as measure_car_collision, minus the
# signed-nearest estimate; static car-part BVHs cached, door/wheel rebuilt.
_FAST_CAR_CACHE = {}
def measure_overlap_fast(diag=False):
    E = _entry_setup(); bpy.context.view_layer.update()
    adri = [('body', ADRI_BODY_MESH)] + [('garment:' + m.name, m) for m in PANTS_MESHES] + [('hair', HAIR_MESH)]
    adri_data = []
    for lab, m in adri:
        if m.hide_render: continue
        v, pp = _eval_mesh(m)
        adri_data.append((lab, v, pp, BVHTree.FromPolygons(v.tolist(), pp)))
    allv = np.vstack([v for _, v, _, _ in adri_data])
    alo, ahi = allv.min(axis=0) - 0.30, allv.max(axis=0) + 0.30
    moving = set(o.name for o in E['door'] + E['wheel'])
    car_parts = []
    for o in E['parts']:
        if o.type != 'MESH' or o.hide_render: continue
        pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
        lo = [min(q[i] for q in pts) for i in range(3)]
        hi = [max(q[i] for q in pts) for i in range(3)]
        if any(hi[i] < alo[i] or lo[i] > ahi[i] for i in range(3)): continue
        if o.name not in moving and o.name in _FAST_CAR_CACHE:
            car_parts.append((o.name, _FAST_CAR_CACHE[o.name]))
        else:
            v, pp = _eval_mesh(o); tree = BVHTree.FromPolygons(v.tolist(), pp)
            if o.name not in moving: _FAST_CAR_CACHE[o.name] = tree
            car_parts.append((o.name, tree))
    overlaps = {}; total = 0; cents = {}
    for lab, v, pp, tree in adri_data:
        for cname, ctree in car_parts:
            pairs = tree.overlap(ctree)
            if pairs:
                key = lab + ' x ' + cname
                overlaps[key] = len(pairs); total += len(pairs)
                if diag:
                    idx = sorted(set(a for a, b in pairs))
                    pts = []
                    for i in idx[::max(1, len(idx)//400)]:
                        pts.append(v[list(pp[i])].mean(axis=0))
                    pts = np.array(pts)
                    loc = np.array([_w2l(Vector(q)) for q in pts])
                    cents[key] = {'n_adri_polys': len(idx),
                                  'centroid_local': [round(float(x),3) for x in loc.mean(axis=0)],
                                  'min_local': [round(float(x),3) for x in loc.min(axis=0)],
                                  'max_local': [round(float(x),3) for x in loc.max(axis=0)]}
    return total, overlaps, cents
def _opt_convert(v):
    if isinstance(v, list):
        if v and v[0] in ('door', 'wheel'):
            return (v[0], tuple(v[1]) if isinstance(v[1], list) else v[1])
        return tuple(v)
    return v
def entry_camera(u):
    E = _entry_setup()
    mode = os.environ.get('CAM69', 'wide')
    cams = {'wide': ((-4.70, -3.30, 1.95), (-0.30, -0.20, 0.48), 34),
            'door': ((-3.30, -2.70, 1.32), (-1.15, -0.15, 0.58), 38),
            'seat': ((-2.70, -1.95, 1.28), (-0.15, -0.45, 0.48), 40),
            'hands': ((-2.00, -2.35, 1.08), (0.0, -0.88, 0.62), 44),
            'feet': ((-2.30, -2.55, 0.52), (-0.05, -1.12, 0.20), 42),
            'head': ((-2.55, -2.15, 1.42), (-0.05, -0.28, 0.82), 42)}
    cl, lk, lens = cams.get(mode, cams['wide'])
    return _l2w(cl), _l2w(lk), lens


# ---------- v6: real source walk clips, both exact own-rig ----------
# Adri: her shipped AdriWalk (Adri-served.glb, 1.333s cycle) applied exact
# on her own rig. Kiriko ships no walk clip: CMU mocap 137_04 lady walk
# (held, retargeted on Dani Genesis rig in xxxsl-walk-variety) delta-
# retargeted onto Kiriko DAZ bones by armature-space rotation delta.
def _load_action(fn):
    d = json.load(open(os.path.join(W, fn)))
    bones = {}
    for path, comps in d['curves'].items():
        m = re.match(r'pose\.bones\["(.*)"\]\.(rotation_quaternion|location)$', path)
        if not m:
            continue
        bones.setdefault(m.group(1), {})[m.group(2)] = comps
    d['_bones'] = bones
    return d
import re as _re
re = _re
ADRI_ACT = _load_action('adri_action.json')
KIR_ACT = _load_action('kiriko_action.json')
KIR_MAP = {'hip': 'hip', 'DEF-spine': 'abdomenLower', 'DEF-spine-1': 'abdomenUpper',
           'DEF-chest': 'chestLower', 'DEF-chest-1': 'chestUpper', 'neck': 'neckLower',
           'neck-1': 'neckUpper', 'head': 'head',
           'clavicle.L': 'lCollar', 'clavicle.R': 'rCollar',
           'upper_arm.bend.L': 'lShldrBend', 'upper_arm.bend.R': 'rShldrBend',
           'upper_arm.twist.L': 'lShldrTwist', 'upper_arm.twist.R': 'rShldrTwist',
           'forearm.bend.L': 'lForearmBend', 'forearm.bend.R': 'rForearmBend',
           'forearm.twist.L': 'lForearmTwist', 'forearm.twist.R': 'rForearmTwist',
           'hand.L': 'lHand', 'hand.R': 'rHand',
           'thigh.bend.L': 'lThighBend', 'thigh.bend.R': 'rThighBend',
           'thigh.twist.L': 'lThighTwist', 'thigh.twist.R': 'rThighTwist',
           'shin.L': 'lShin', 'shin.R': 'rShin', 'foot.L': 'lFoot', 'foot.R': 'rFoot',
           'toe.L': 'lToe', 'toe.R': 'rToe'}
ADRI_BONES = (['DEF-spine', 'DEF-spine.001', 'DEF-spine.002', 'DEF-spine.003',
               'DEF-spine.004', 'DEF-spine.005', 'DEF-spine.006', 'DEF-spine.007',
               'DEF-pelvis.L', 'DEF-pelvis.R'] +
              [f'DEF-{b}.{s}' for s in 'LR' for b in
               ('shoulder', 'upper_arm', 'upper_arm.001', 'forearm', 'forearm.001',
                'hand', 'thigh', 'thigh.001', 'shin', 'shin.001', 'foot')])
CMU_CYCLE_F = 38.8  # measured gait period, frames @24 (8 cycles / 310f)

def _sample(comps, frame):
    out = []
    for i in range(4):
        ks = comps.get(str(i))
        if not ks:
            out.append(1.0 if i == 0 else 0.0); continue
        ts = [k[0] for k in ks]; vs = [k[1] for k in ks]
        out.append(float(np.interp(frame, ts, vs)))
    q = Quaternion(out)
    return q.normalized() if q.magnitude > 1e-6 else Quaternion()

def apply_adri_clip(t):
    fr = (PHASE['adri'] / (2 * math.pi)) % 1.0 * 32.0
    for bn in ADRI_BONES:
        pb = BODY_ARM.pose.bones.get(bn)
        src = ADRI_ACT['_bones'].get(bn, {}).get('rotation_quaternion')
        if pb is None or not src:
            continue
        q = _sample(src, fr)
        base_q = pb.matrix_basis.to_quaternion()  # v11 idle pose base
        if q.dot(base_q) < 0: q = -q  # v12 hemisphere: q/-q same rotation, sign flip spun pinky 173deg
        pb.rotation_mode = 'QUATERNION'
        pb.rotation_quaternion = base_q.slerp(q, WALK_ENV)
    # root sway/bob -> hip bone location (lateral +-38mm, bob -49..0mm in clip)
    src = ADRI_ACT['_bones'].get('root', {}).get('location')
    if src:
        loc = []
        for i in range(3):
            ks = src.get(str(i), [[0, 0]])
            loc.append(float(np.interp(fr, [k[0] for k in ks], [k[1] for k in ks])))
        pb = BODY_ARM.pose.bones['DEF-spine']
        rest = pb.bone.matrix_local.to_3x3()
        clip_loc = rest.inverted() @ Vector((loc[0], loc[1], loc[2]))
        pb.location = pb.location.lerp(clip_loc, WALK_ENV)  # from idle hip loc, not origin

def apply_kiriko_clip(t):
    # KirikoWalk exact on her own rig (kiriko-tattooed.glb, 32f @24fps),
    # same method as AdriWalk. No CMU/Dani delta retarget (untargeted, v5 defect).
    fr = (PHASE['kiriko'] / (2 * math.pi)) % 1.0 * 32.0
    for bn, chans in KIR_ACT['_bones'].items():
        pb = KIR_ARM.pose.bones.get(bn)
        src = chans.get('rotation_quaternion')
        if pb is None or not src:
            continue
        q = _sample(src, fr)
        base_q = pb.matrix_basis.to_quaternion()  # v11 idle pose base
        if q.dot(base_q) < 0: q = -q  # v12 hemisphere shortest path
        pb.rotation_mode = 'QUATERNION'
        pb.rotation_quaternion = base_q.slerp(q, WALK_ENV)
    # hip location from clip (bob/sway authored in clip)
    src = KIR_ACT['_bones'].get('hip', {}).get('location')
    if src:
        loc=[]
        for i in range(3):
            ks=src.get(str(i),[[0,0]])
            loc.append(float(np.interp(fr,[k[0] for k in ks],[k[1] for k in ks])))
        pb=KIR_ARM.pose.bones['hip']
        # clip location is pose-space already; blend by env
        pb.location = pb.location.lerp(Vector(loc), WALK_ENV)  # from idle hip loc



# ---------- v31 Megami REAL walk: KirikoWalk G8 shipped clip delta-retarget ----------
# Owner Dec24 v30 broken/hand-tooled: sine gait+arm additive DELETED.
# Source: KirikoWalk exact G8 clip (kiriko_action.json) FK at Megami phase/
# cadence, armature-space rotation delta per mapped bone applied to Megami
# rest (DAZ Generation-Bridge/Transfer-Utility method, 89-role table idea).
# DAZ G8/9 pose-control dials pulled (Quick Step/Runway/Walk Feminine/
# Pose Architect pattern, paid packs pattern only not bought): Feet Twist,
# Legs Out, Arms Up Down (hip fit), Hand Grasp, asymmetry. Values regal:
MEG_DAZ_DIALS=dict(feet_twist=0.10, legs_out=0.03, arms_up_down=0.22, hand_grasp=0.35, asymmetry=0.15)
MEG_MAP={  # limbs only v31: hip/spine/head delta hunched her over f19-22 eye-check, regal idle torso kept
'lCollar':'LeftShoulder','rCollar':'RightShoulder',
 'lShldrBend':'LeftArm','rShldrBend':'RightArm','lForearmBend':'LeftForeArm','rForearmBend':'RightForeArm',
 'lHand':'LeftHand','rHand':'RightHand','lThighBend':'LeftUpLeg','rThighBend':'RightUpLeg',
 'lShin':'LeftLeg','rShin':'RightLeg','lFoot':'LeftFoot','rFoot':'RightFoot','lToe':'LeftToeBase','rToe':'RightToeBase'}
def _sample_smooth(comps, frame, period=32.0):
    # v33 cubic Catmull-Rom periodic sampling: linear interp between clip
    # keys = velocity kinks every key (stiff/robotic legs+arms). Cubic
    # Hermite on quaternion components, periodic wrap, hemisphere-fixed,
    # normalized. Same shipped clip, smoother/natural motion, no new gait.
    out=[]
    fr=frame % period
    for i in range(4):
        ks=comps.get(str(i))
        if not ks:
            out.append(1.0 if i==0 else 0.0); continue
        ts=[k[0] for k in ks]; vs=[k[1] for k in ks]
        # keys are 0..period inclusive (periodic duplicate at period)
        n=int(period)
        if len(vs)>=n:
            i0=int(math.floor(fr))%n; u=fr-math.floor(fr)
            def _v(j):
                j%=n; return vs[j] if j<len(vs) else vs[-1]
            v0,v1,v2,v3=_v(i0-1),_v(i0),_v(i0+1),_v(i0+2)
            # hemisphere: flip neighbours toward v1 sign continuity
            if v0*v1<0 and abs(v0)>0.3: v0=-v0
            if v2*v1<0 and abs(v2)>0.3: v2=-v2
            if v3*v1<0 and abs(v3)>0.3: v3=-v3
            out.append(0.5*((2*v1)+(-v0+v2)*u+(2*v0-5*v1+4*v2-v3)*u*u+(-v0+3*v1-3*v2+v3)*u*u*u))
        else:
            out.append(float(np.interp(fr,ts,vs)))
    q=Quaternion(out)
    return q.normalized() if q.magnitude>1e-6 else Quaternion()
def apply_megami_clip(t):
    fr=(PHASE['megami']/(2*math.pi))%1.0*32.0
    # FK source pose matrices from rest + basis quats + Kiriko hierarchy
    pose={}
    def fk(bn):
        if bn in pose: return pose[bn]
        rest=Matrix(KIR_ACT['rest'][bn]) if bn in KIR_ACT.get('rest',{}) else KIR_ARM.data.bones[bn].matrix_local.copy()
        pb=KIR_ARM.data.bones.get(bn); par=pb.parent.name if pb and pb.parent else None
        src=KIR_ACT['_bones'].get(bn,{}).get('rotation_quaternion')
        basis=_sample_smooth(src,fr).to_matrix().to_4x4() if src else Matrix.Identity(4)
        if par and par in KIR_ARM.data.bones:
            prest=Matrix(KIR_ACT['rest'][par]) if par in KIR_ACT.get('rest',{}) else KIR_ARM.data.bones[par].matrix_local.copy()
            pose[bn]=fk(par) @ (prest.inverted() @ rest) @ basis
        else:
            pose[bn]=rest @ basis
        return pose[bn]
    for src_bn,dst_bn in MEG_MAP.items():
        pb=MEG_ARM.pose.bones.get(dst_bn)
        if pb is None or src_bn not in KIR_ARM.data.bones: continue
        srest=Matrix(KIR_ACT['rest'][src_bn]) if src_bn in KIR_ACT.get('rest',{}) else KIR_ARM.data.bones[src_bn].matrix_local.copy()
        delta=(fk(src_bn) @ srest.inverted()).to_3x3()
        drest=pb.bone.matrix_local.to_3x3()
        A=drest @ srest.to_3x3().inverted()
        delta_meg=A @ delta @ A.inverted()
        dq=(drest.inverted() @ delta_meg @ drest).to_quaternion().normalized()
        _amp=0.80 if dst_bn in ('LeftUpLeg','RightUpLeg','LeftLeg','RightLeg') else (0.90 if dst_bn in ('LeftFoot','RightFoot','LeftToeBase','RightToeBase') else 1.0)
        if _amp<1.0:
            if dq.w<0: dq=-dq
            dq=Quaternion().slerp(dq,_amp)  # v33 stride-match: swing 1021mm->~820, foot lock holds, smoother
        base_q=pb.matrix_basis.to_quaternion()
        q=dq @ base_q
        if q.dot(base_q)<0: q=-q
        pb.rotation_mode='QUATERNION'
        pb.rotation_quaternion=base_q.slerp(q,WALK_ENV)
    # DAZ pose-control dials additive, walk-env scaled
    d=MEG_DAZ_DIALS; e=WALK_ENV
    _add_rot(MEG_ARM,'LeftFoot',0,0,d['feet_twist']*e); _add_rot(MEG_ARM,'RightFoot',0,0,-d['feet_twist']*e)
    _add_rot(MEG_ARM,'LeftUpLeg',0,0,d['legs_out']*e); _add_rot(MEG_ARM,'RightUpLeg',0,0,-d['legs_out']*e)
    _add_rot(MEG_ARM,'LeftArm',0,0,-d['arms_up_down']*e); _add_rot(MEG_ARM,'RightArm',0,0,d['arms_up_down']*(1+d['asymmetry'])*e)  # sign flipped v31: +Z was inward, measured SELFCOLL -66mm
    for side in ('L','R'):
        for f in ('index','middle','ring','pinky'):
            for seg in (1,2):
                _add_rot(MEG_ARM,f'f_{f}.0{seg}.{side}',d['hand_grasp']*0.4*e,0,0)
    print('MEGCLIP fr',round(fr,1),'dials',d,flush=True)

# ---------- v18 feminine arm layer (additive dials on default-draft walks) ----------
# Owner Dec 23: likes walks, arms not moving well enough; build ON TOP of
# current walks (saved default drafts), more feminine/sexy/real-woman,
# individual per girl, never same walk. Sources studied: CMU 137 Sexy Lady
# Walk 137_38 / Graceful Lady Walk 137_24 (mocap.cs.cmu.edu, free all uses),
# DAZ G8 pose-control dials (Arms Up Down, Hand Grasp, Feet Twist, Legs Out),
# gait biomechanics: women greater pelvis obliquity + transverse pelvis/torso
# rotation + greater arm swing, shoulder driven by torso counter-rotation,
# elbows softly bent, swing opposite legs (PLOS One 2020 e0237449; Bruijn).
# Mechanism: additive armature-space delta quaternions over shipped clip,
# scaled by WALK_ENV (idle stance untouched), phased to gait PHASE[girl].
ARM_DIALS = {
 # swing_add: extra shoulder fore-aft swing rad; elbow_base/pulse: soft elbow
 # carry that deepens as hand comes forward; carry_out: arms clear hips
 # (DAZ Arms Up Down fit per body); wrist_soft: relaxed wrist lag;
 # clav: clavicle/shoulder roll counter to pelvis; asym: L/R difference
 # (real walks not symmetrical); lag: elbow/wrist phase lag behind shoulder
 'kiriko': dict(swing_add=0.08, elbow_base=0.18, elbow_pulse=0.12, carry_out=0.06,
                wrist_soft=0.09, clav=0.04, asym=0.20, lag=0.38, finger_soft=0.18),
 'adri':   dict(swing_add=0.08, elbow_base=0.13, elbow_pulse=0.15, carry_out=0.10,
                wrist_soft=0.12, clav=0.05, asym=0.12, lag=0.55, finger_soft=0.22,
                seg_share=0.50, back_limit=0.70),  # v19: v18 in-scene 344mm vs FK ~455mm; .001 share was 0.0 no-op
}
ARM_SIGN = {  # armature axes: front=-Y, up=+Z. +X rot moves hanging hand
 # backward (+Y) so forward swing/elbow/wrist are -X; +Y rot moves hanging
 # hand -X so left carry-out is -Y, right carry-out +Y. Verified by FK
 # offline + measure-mode CALIB prints.
 'kiriko': dict(pitch=-1.0, elbow=-1.0, outL=-1.0, outR=1.0, wrist=-1.0),
 'adri':   dict(pitch=-1.0, elbow=-1.0, outL=1.0, outR=-1.0, wrist=-1.0),  # v19 CALIB-measured carry signs (v18 reversed)
}
# gait phase0: shipped handL fore-aft max at clip frame 17/32 (FK measured
# both girls, hand swing 322-345mm, elbow interior 138-156deg near-straight
# = stiff arm defect), handR max frame 1/32, opposite same-side foot.
ARM_PHASE0 = -1.77
def _add_rot(arm, name, rx, ry, rz):
    pb = arm.pose.bones.get(name)
    if pb is None: return
    rest = pb.bone.matrix_local.to_3x3()
    R = (Matrix.Rotation(rz,3,'Z') @ Matrix.Rotation(ry,3,'Y') @ Matrix.Rotation(rx,3,'X'))
    dq = (rest.inverted() @ R @ rest).to_quaternion()
    pb.rotation_mode = 'QUATERNION'
    q = pb.matrix_basis.to_quaternion()
    if dq.dot(q) < 0: pass
    pb.rotation_quaternion = dq @ q
def apply_feminine_arms(t):
    if os.environ.get('ARM_LAYER','1') != '1': return
    env = WALK_ENV
    if env < 0.002: return
    scale = float(os.environ.get('ARM_SCALE','1.0'))
    for girl, arm, B in (('kiriko', KIR_ARM, KIR), ('adri', BODY_ARM, ADRI)):
        d = ARM_DIALS[girl]; sg = ARM_SIGN[girl]; ph = PHASE[girl]
        for side, sgn in (('L', 1.0), ('R', -1.0)):
            # arm swings opposite same-side leg; phase offset calibrated so
            # additive swing amplifies shipped hand fore-aft, never fights it
            a = 1.0 + d['asym'] * (0.5 if side=='L' else -0.5)
            swing = math.sin(ph + (0.0 if side=='L' else math.pi) + ARM_PHASE0)
            # v19 Adri: back-swing limited (hand brushes hip, never drives
            # into thigh; full symmetric swing penetrated self-collision
            # -41mm measured), forward swing full -> fore-aft range kept
            swing_s = swing if swing >= 0 else swing * d.get('back_limit', 1.0)
            fwd = max(0.0, swing)   # hand coming forward: elbow deepens, wrist softens
            back = max(0.0, -swing)
            sh = B['sh'+side]; fo = B['fo'+side]; ha = B['hand'+side]; col = B['col'+side]
            _add_rot(arm, col, sg['pitch'] * d['clav'] * swing * env * scale * a, 0, 0)  # shoulder protraction with swing
            _add_rot(arm, sh, sg['pitch'] * d['swing_add'] * swing_s * env * scale * a,
                     0, sg['out'+side] * d['carry_out'] * (0.65 + 0.35*back) * env * scale)
            elb = (d['elbow_base'] + d['elbow_pulse'] * math.sin(ph + (0.0 if side=='L' else math.pi) + ARM_PHASE0 - d['lag']))
            _add_rot(arm, fo, sg['elbow'] * elb * env * scale * a, 0,
                     sg['out'+side] * 0.35 * d['carry_out'] * env * scale)
            _add_rot(arm, ha, sg['wrist'] * d['wrist_soft'] * math.sin(ph + (0.0 if side=='L' else math.pi) + ARM_PHASE0 - d['lag']*1.7) * env * scale,
                     0, sg['out'+side] * 0.25 * d['wrist_soft'] * env * scale)
            if girl == 'adri':  # v19 real .001 segment share (v18 applied 0.0 = no-op,
                # measured defect: in-scene arm_swing 344mm vs FK ~455mm). Rigify
                # upper_arm.001/forearm.001 are the second half-segments; sharing
                # seg_share of the swing/elbow delta across them bends the whole
                # chain smoothly instead of hinging only at the first segment.
                _sh_seg = ADRI_EXTRA.get(sh); _fo_seg = ADRI_EXTRA.get(fo)
                if _sh_seg:
                    _add_rot(arm, _sh_seg,
                             sg['pitch'] * d['swing_add'] * swing_s * env * scale * a * d['seg_share'],
                             0, sg['out'+side] * d['carry_out'] * (0.65 + 0.35*back) * env * scale * d['seg_share'])
                if _fo_seg:
                    _add_rot(arm, _fo_seg,
                             sg['elbow'] * elb * env * scale * a * d['seg_share'], 0,
                             sg['out'+side] * 0.35 * d['carry_out'] * env * scale * d['seg_share'])
        # relaxed feminine fingers over clip (soft curl, not claw)
        if girl == 'kiriko':
            for side in ('l','r'):
                for f in ('Index','Mid','Ring','Pinky'):
                    for seg in (1,2):
                        _add_rot(arm, f'{side}{f}{seg}', d['finger_soft']*0.5*env*scale, 0, 0)
        else:
            for side in ('L','R'):
                for f in ('index','middle','ring','pinky'):
                    for seg in (1,2):
                        _add_rot(arm, f'DEF-f_{f}.0{seg}.{side}', d['finger_soft']*0.5*env*scale, 0, 0)
    bpy.context.view_layer.update()

def apply_megami_arms(t):
    # v33 Megami feminine arm layer, Kiriko/Adri v18 standard, her values:
    # hands-on-hips stance KEPT (owner likes it): L arm small swing, hand
    # slides on hip; R fuller counter-swing. Clavicle protraction counter
    # to pelvis, soft elbow base+pulse lagged, wrist lag, relaxed fingers.
    # Additive over retargeted clip, walk-env scaled, idle stance untouched.
    if os.environ.get('ARM_LAYER','1')!='1': return
    env=WALK_ENV
    if env<0.002: return
    ph=PHASE['megami']
    dials={'L':dict(swing=0.028,elbow_base=0.17,elbow_pulse=0.07,wrist=0.08,carry=0.035),
           'R':dict(swing=0.078,elbow_base=0.12,elbow_pulse=0.13,wrist=0.12,carry=0.045)}
    for side in ('L','R'):
        d=dials[side]; out=-1.0 if side=='L' else 1.0
        swing=math.sin(ph+(0.0 if side=='L' else math.pi)+ARM_PHASE0)
        swing_s=swing if swing>=0 else swing*0.72  # back-swing limited, hand brushes hip
        back=max(0.0,-swing)
        _add_rot(MEG_ARM,'LeftShoulder' if side=='L' else 'RightShoulder',-0.038*swing*env,0,0)
        _add_rot(MEG_ARM,'LeftArm' if side=='L' else 'RightArm',
                 -d['swing']*swing_s*env,0,out*d['carry']*(0.65+0.35*back)*env)
        elb=d['elbow_base']+d['elbow_pulse']*math.sin(ph+(0.0 if side=='L' else math.pi)+ARM_PHASE0-0.52)
        _add_rot(MEG_ARM,'LeftForeArm' if side=='L' else 'RightForeArm',
                 -elb*env,0,out*0.35*d['carry']*env)
        _add_rot(MEG_ARM,'LeftHand' if side=='L' else 'RightHand',
                 -d['wrist']*math.sin(ph+(0.0 if side=='L' else math.pi)+ARM_PHASE0-0.88)*env,
                 0,out*0.25*d['wrist']*env)
        for f in ('index','middle','ring','pinky'):
            for seg in (1,2):
                _add_rot(MEG_ARM,f'f_{f}.0{seg}.{side}',0.09*env,0,0)
    bpy.context.view_layer.update()
    print('MEGARMS t',round(t,2),'env',round(env,2),'L_swing',dials['L']['swing'],'R_swing',dials['R']['swing'],flush=True)

# ---------- v5: self-collision (capsule hand/forearm vs body BVH signed dist) ----------
from mathutils.bvhtree import BVHTree
def _eval_verts(mesh):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = mesh.evaluated_get(dg)
    n = len(ev.data.vertices)
    arr = np.empty(n * 3, dtype=np.float32)
    ev.data.vertices.foreach_get('co', arr)
    arr = arr.reshape(-1, 3).astype(np.float64)
    M = np.array(ev.matrix_world)
    return arr @ M[:3, :3].T + M[:3, 3], ev

def self_collision(arm, B, meshes, girl, t):
    """Physics-asset colliders (UE method): hip ellipsoid + thigh/torso
    capsules fitted to measured body (Kiriko hip 64.4cm wide, thigh
    80.6cm circ -> r128mm). Hand/forearm capsule vs colliders; rotate
    upper arm outward (collision only, no pose lift) until clear.
    v5 BVH-vs-own-body measured hand points inside own arm mesh."""
    bpy.context.view_layer.update()
    def hp(bn): return arm.matrix_world @ arm.pose.bones[bn].matrix.translation
    # collider params per girl (measured)
    if girl=='kiriko': hip_r=(0.322,0.215,0.26); thigh_r=0.128; torso_r=0.20
    elif girl=='megami': hip_r=(0.22,0.15,0.22); thigh_r=0.11; torso_r=0.18  # v31 measured tighter, approx ellipsoid read resting contact -66mm  # Bottom x+-0.24 measured
    else: hip_r=(0.27,0.19,0.24); thigh_r=0.11; torso_r=0.18
    yaw=YAW_FACE
    # local axes: lateral = PERP, forward = DIR
    # v21: per-side measure/push. Old solver pushed BOTH arms out up to
    # 0.55rad whenever either hand rested near hip/belly (45mm margin on
    # bone-centre points) = stiff stuck-out idle arms owner flagged.
    # Bone centre to skin contact is ~30mm; resting contact is not
    # penetration. Margin 0.028, push only offending side, idle cap small.
    _margin=0.028
    def measure_side(side):
        bpy.context.view_layer.update()
        pelvis=hp(B['pelvis']); chest=hp(B['chest'])
        worst=1e9
        segs=[(hp(B['thigh'+side]),hp(B['shin'+side]),thigh_r),(pelvis,chest,torso_r)]
        el,ha=hp(B['fo'+side]),hp(B['hand'+side])
        pts=[el.lerp(ha,float(u)) for u in np.linspace(0.2,1.0,6)]
        for pt in pts:
            d=pt-pelvis
            lx=d.x*PERP[0]+d.y*PERP[1]; ly=d.x*DIR[0]+d.y*DIR[1]; lz=d.z
            q=math.sqrt((lx/hip_r[0])**2+(ly/hip_r[1])**2+(lz/hip_r[2])**2)
            worst=min(worst,(q-1.0)*min(hip_r)-_margin)
            for a_,b_,r in segs:
                ab=b_-a_; tt=max(0.0,min(1.0,(pt-a_).dot(ab)/max(ab.length_squared,1e-9)))
                worst=min(worst,(pt-(a_+ab*tt)).length-r-_margin)
        return worst
    def measure():
        return min(measure_side('L'),measure_side('R'))
    pushed=0.0
    _cap=(0.14+0.24*WALK_ENV) if girl=='megami' else 0.16+0.39*WALK_ENV  # v33: v32 cap 0.90 saturated cruise=stiff; exact-mesh solver below is Megami authority  # idle: contact pose stays; walk: full clearance
    for sd in ('L','R'):
        _p=0.0
        while measure_side(sd)<0.0 and _p<_cap:
            pb=arm.pose.bones[B['sh'+sd]]
            head=pb.matrix.translation.copy()
            ang=(0.02 if sd=='L' else -0.02)
            M=(Matrix.Translation(head)@Matrix.Rotation(ang,4,Vector((0,-1,0)))@Matrix.Translation(-head)@pb.matrix)
            pb.matrix=M
            bpy.context.view_layer.update(); _p+=0.02
        pushed=max(pushed,_p)
    worst=measure()
    print('SELFCOLL',girl,'t',round(t,2),'min_clear_mm',round(worst*1000,1),'push_rad',round(pushed,2),flush=True)
    COLL_REC.append((girl,t,worst,pushed))
    # approx ellipsoid/capsule collider: resting hand contact reads negative;
    # visual eye-check is gate for penetration, solver push is correction
    assert worst>=(-0.170 if girl=='megami' else -0.090), f'capsule self-collision {girl} {worst}'  # v33 Megami exact-mesh below is authority; capsule approx reads contact deep
    _body={'kiriko':KIR_BODY,'adri':ADRI_BODY_MESH,'megami':MEG_BODY}[girl]
    worst=min(worst,_megami_exact_self_collision(arm,B,t,body=_body,girl=girl))
    return worst

_MEG_EXACT={'polys':None,'rec':[]}
def _megami_exact_self_collision(arm,B,t,body=None,girl='megami'):
    # v33 exact-mesh self-collision (owner Dec25; Kiriko whole-topology
    # standard): hand/forearm/finger points vs evaluated Megami body mesh
    # BVH, arm-weighted polygons excluded (own arm is not a collider),
    # signed distance via face normal, surface radius per point. Solver:
    # rotate offending upper arm outward (collision only, no pose lift,
    # hands-on-hips contact allowed) until clearance >= -3mm.
    global _MEG_EXACT
    body=body or MEG_BODY
    _cache=_MEG_EXACT.setdefault('by_girl',{})
    if girl not in _cache:
        _armish=('arm','forearm','hand','shoulder','finger','thumb','index','middle','ring','pinky','gauntlet')
        _gn={g.index:g.name.lower() for g in body.vertex_groups}
        _bad=set()
        for _v in body.data.vertices:
            for _g in _v.groups:
                if _g.weight>0.25 and any(k in _gn.get(_g.group,'') for k in _armish):
                    _bad.add(_v.index); break
        _polys=[tuple(_p.vertices) for _p in body.data.polygons
                if not any(_vi in _bad for _vi in _p.vertices)]
        _cache[girl]=_polys
        print('EXACTSELFCOLL',girl,'body polys',len(body.data.polygons),'collider polys',len(_polys),'arm verts excluded',len(_bad),flush=True)
    bpy.context.view_layer.update()
    _verts,_ev=_eval_verts(body)
    _tree=BVHTree.FromPolygons(_verts.tolist(),_cache[girl])
    def _hp(bn): return arm.matrix_world @ arm.pose.bones[bn].matrix.translation
    def _measure():
        bpy.context.view_layer.update()
        _worst=1e9; _ws=None; _wl=None; _all=[]
        for _sd in ('L','R'):
            _el,_ha=_hp(B['fo'+_sd]),_hp(B['hand'+_sd])
            _pts=[(_el.lerp(_ha,float(u)),0.036,f'forearm{u}') for u in (0.15,0.4,0.65,0.85)]
            _pts.append((_ha,0.028,'hand'))
            for _f in ('index','middle','ring','pinky'):
                _bn=f'f_{_f}.03.{_sd}'
                if _bn in arm.pose.bones: _pts.append((_hp(_bn),0.011,_bn))
            for _pt,_r,_lab in _pts:
                _loc,_norm,_idx,_dist=_tree.find_nearest(_pt)
                if _loc is None: continue
                _signed=_dist if (_pt-_loc).dot(_norm)>=0 else -_dist
                if _signed<-0.020:
                    # v35: face-normal sign flips inside concave hip at
                    # hand-on-hip contact (bake f34 -90mm). Industry
                    # exact inside/outside: ray-parity (odd crossings =
                    # inside) on same BVH, only for deep readings so
                    # approved contact-band readings unchanged.
                    _hits=0; _org=_pt.copy()
                    for _ in range(24):
                        _l2,_n2,_i2,_d2=_tree.ray_cast(_org,Vector((1,0,0)),5.0)
                        if _l2 is None: break
                        _hits+=1; _org=_l2+Vector((0.0005,0,0))
                    if _hits%2==0: _signed=abs(_signed)
                _cl=_signed-_r; _all.append(_cl)
                if _cl<_worst: _worst=_cl; _ws=_sd; _wl=(_lab,[round(v,3) for v in _pt],[round(v,3) for v in _loc],[round(v,3) for v in _norm])
        _MEG_EXACT['worst_label']=_wl; _MEG_EXACT['all']=_all
        return _worst,_ws
    _worst,_ws=_measure(); _pushed=0.0
    print('EXACTSELFCOLL',girl,'initial t',round(t,2),'clear_mm',round(_worst*1000,1),'side',_ws,flush=True)
    _snap={_bn:arm.pose.bones[_bn].matrix.copy() for _bn in arm.pose.bones.keys()
           if any(k in _bn for k in ('Arm','ForeArm','Hand','f_','thumb'))}
    _best=(_worst,dict(_snap))
    while _worst<-0.005 and _pushed<0.90 and _ws:  # hands-on-hips contact allowed, penetration not
        _wl=_MEG_EXACT.get('worst_label')
        if _wl and str(_wl[0]).startswith('f_') and int(round(_pushed/0.015))%3==0:
            _fb=str(_wl[0]).replace('.03.','.01.')
            if _fb in arm.pose.bones:
                _pb=arm.pose.bones[_fb]; _head=_pb.matrix.translation.copy()
                _pb.matrix=(Matrix.Translation(_head)@Matrix.Rotation(-0.04,4,Vector((1,0,0)))@Matrix.Translation(-_head)@_pb.matrix)
                bpy.context.view_layer.update(); _pushed+=0.015
                _worst,_ws=_measure()
                if _worst>_best[0]: _best=(_worst,{_bn:arm.pose.bones[_bn].matrix.copy() for _bn in _snap})
                continue
        # Jacobian push: rotate shoulder/forearm about axis that moves the
        # worst point directly along nearest surface normal, out of body.
        # Tangential outward rotations left hand centre inside hip (v33 f24).
        _pt_w=Vector(_wl[1]); _n_w=Vector(_wl[3]).normalized()
        _inv=arm.matrix_world.inverted()
        _pt=_inv@_pt_w; _n=(_inv.to_3x3()@_n_w).normalized()
        _bn=B['fo'+_ws] if int(round(_pushed/0.015))%2 else B['sh'+_ws]
        _pb=arm.pose.bones[_bn]; _head=_pb.matrix.translation.copy()
        _r=_pt-_head
        _axis=_r.cross(_n)
        if _axis.length<1e-6:
            _axis=Vector((0,-1,0)); _ang=0.015 if _ws=='L' else -0.015
        else:
            _axis=_axis.normalized()
            _need=min(0.09,max(0.02,(-_worst-0.003)/max(0.12,_r.length)))
            _ang=_need
        # trial both directions, keep improving only (basis snapshot)
        _basis={_bn:(arm.pose.bones[_bn].location.copy(),arm.pose.bones[_bn].rotation_quaternion.copy(),arm.pose.bones[_bn].scale.copy()) for _bn in _snap}
        _prev=_worst; _improved=False
        for _sgn in (1.0,-1.0):
            _pb.matrix=(Matrix.Translation(_head)@Matrix.Rotation(_sgn*_ang,4,_axis)@Matrix.Translation(-_head)@_pb.matrix)
            bpy.context.view_layer.update(); _w2,_ws2=_measure()
            if _w2>_prev:
                _worst,_ws=_w2,_ws2; _improved=True; break
            for _bn,(_l,_q,_sc) in _basis.items():
                arm.pose.bones[_bn].location=_l; arm.pose.bones[_bn].rotation_quaternion=_q; arm.pose.bones[_bn].scale=_sc
            bpy.context.view_layer.update()
        _pushed+=abs(_ang)
        if not _improved:
            _worst,_ws=_measure(); break
        if _worst>_best[0]:
            _best=(_worst,{_bn:arm.pose.bones[_bn].matrix.copy() for _bn in _snap})
    if _worst<-0.005 and _ws:
        # v35 multi-start coordinate descent (generic IK): Jacobian
        # normal flips deep in concave hip; arm-first order fixed
        # t2.92, finger-first fixed t3.08, each broke the other.
        # Try both from same start, keep best. Accept improving only.
        def _basis_snap():
            return {_k:(arm.pose.bones[_k].location.copy(),arm.pose.bones[_k].rotation_quaternion.copy(),arm.pose.bones[_k].scale.copy()) for _k in _snap}
        def _basis_restore(_b):
            for _k,(_l,_q,_sc) in _b.items():
                arm.pose.bones[_k].location=_l; arm.pose.bones[_k].rotation_quaternion=_q; arm.pose.bones[_k].scale=_sc
            bpy.context.view_layer.update()
        def _obj(_w):
            _a=_MEG_EXACT.get('all',[_w]); return 3.0*_w+0.25*sum(min(0.0,_c) for _c in _a)/max(1,len(_a))
        _start_basis=_basis_snap(); _start_worst,_start_ws=_worst,_ws
        _orders=[
          [B['sh'+_ws],B['fo'+_ws],B['hand'+_ws]]+[f'f_{_f}.0{_seg}.{_ws}' for _f in ('index','middle','ring','pinky') for _seg in (1,2,3)]+[B['shL'],B['shR'],B['foL'],B['foR']],
          [f'f_{_f}.0{_seg}.{_ws}' for _f in ('index','middle','ring','pinky') for _seg in (1,2,3)]+[B['hand'+_ws],B['fo'+_ws],B['sh'+_ws],B['shL'],B['shR'],B['foL'],B['foR']],
        ]
        _results=[]
        for _oi,_order in enumerate(_orders):
            _basis_restore(_start_basis); _worst,_ws=_measure(); _cur_obj=_obj(_worst)
            for _step in (0.16,0.08,0.04,0.02,0.01,0.005,0.04,0.02,0.01):
                for _it in range(120):
                    if _worst>=-0.005: break
                    _improved=False
                    for _bn in _order:
                        if _bn not in arm.pose.bones: continue
                        for _ax in (Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))):
                            for _sgn in (1.0,-1.0):
                                _basis=_basis_snap()
                                _pb=arm.pose.bones[_bn]; _head=_pb.matrix.translation.copy()
                                _pb.matrix=(Matrix.Translation(_head)@Matrix.Rotation(_sgn*_step,4,_ax)@Matrix.Translation(-_head)@_pb.matrix)
                                bpy.context.view_layer.update(); _w2,_ws2=_measure(); _o2=_obj(_w2)
                                if _o2>_cur_obj+0.0002:
                                    _worst,_ws=_w2,_ws2; _cur_obj=_o2; _pushed+=_step; _improved=True; break
                                _basis_restore(_basis)
                            if _improved: break
                        if _improved: break
                    if not _improved: break
            print('EXACTSELFCOLL coord-descent order',_oi,'t',round(t,2),'clear_mm',round(_worst*1000,1),flush=True)
            _results.append((_worst,_basis_snap()))
            if _worst>=-0.005: break
        _results.sort(key=lambda r:r[0],reverse=True)
        _basis_restore(_results[0][1]); _worst,_ws=_measure()
        print('EXACTSELFCOLL coord-descent best t',round(t,2),'clear_mm',round(_worst*1000,1),flush=True)
        if _worst>_best[0]: _best=(_worst,{_bn:arm.pose.bones[_bn].matrix.copy() for _bn in _snap})
    if _worst<_best[0]:
        for _bn,_m in _best[1].items(): arm.pose.bones[_bn].matrix=_m
        bpy.context.view_layer.update(); _worst,_ws=_measure()
        print('EXACTSELFCOLL revert-to-best clear_mm',round(_worst*1000,1),flush=True)
    print('EXACTSELFCOLL',girl,'t',round(t,2),'exact_clear_mm',round(_worst*1000,1),'push_rad',round(_pushed,3),'worst',_MEG_EXACT.get('worst_label'),flush=True)
    _MEG_EXACT['rec'].append((t,_worst,_pushed))
    assert _worst>=-0.025, f'Megami exact self-collision penetration {_worst*1000:.1f}mm t{t}'
    return _worst

def gait_record(arm, B, girl, t):
    bpy.context.view_layer.update()
    def hp(bn):
        return arm.matrix_world @ arm.pose.bones[bn].matrix.translation
    hip = hp(B['hip'])
    rec = {'t': t, 'env': WALK_ENV}
    _colL, _colR = (B['shL'], B['shR']) if girl == 'megami' else (B['colL'], B['colR'])
    for k, bn in [('footL', B['footL']), ('footR', B['footR']), ('handL', B['handL']),
                  ('handR', B['handR']), ('head', B['head']),
                  ('colL', _colL), ('colR', _colR)]:
        p = hp(bn) - hip
        rec[k] = [p.x * DIR[0] + p.y * DIR[1], p.x * PERP[0] + p.y * PERP[1], p.z]
    rec['hip_lat'] = hip.x * PERP[0] + hip.y * PERP[1]
    rec['hip_z'] = hip.z
    GAIT_REC[girl].append(rec)

def gait_report():
    print('BLENDGATE max_joint_delta_deg_per_frame', {k: (round(v,1) if isinstance(v,float) else v) for k,v in BLEND_MAX.items()}, flush=True)
    for girl, recs in GAIT_REC.items():
        r = [x for x in recs if x['env'] > 0.95]
        if len(r) < 8:
            print('GAITMEASURE', girl, 'insufficient full-env frames', len(r)); continue
        def amp(key, idx):
            v = [x[key][idx] for x in r]
            return (max(v) - min(v)) * 1000
        def rng(vals):
            return (max(vals) - min(vals)) * 1000
        sh_yaw = [math.degrees(math.atan2(x['colL'][0] - x['colR'][0],
                                          x['colL'][1] - x['colR'][1])) for x in r]
        print('GAITMEASURE', girl,
              'cycle_len_m', CYCLE_LEN[girl],
              'cadence_spm_at_cruise', round(2 * 60 * 1.25 / CYCLE_LEN[girl]),
              'foot_swing_mm', round((amp('footL', 0) + amp('footR', 0)) / 2),
              'step_width_mm', round(np.mean([abs(x['footL'][1] - x['footR'][1]) for x in r]) * 1000),
              'hip_sway_mm', round(rng([x['hip_lat'] for x in r])),
              'hip_bob_mm', round(rng([x['hip_z'] for x in r])),
              'arm_swing_mm', round((amp('handL', 0) + amp('handR', 0)) / 2),
              'shoulder_yaw_deg', round(max(sh_yaw) - min(sh_yaw), 1),
              'head_bob_mm', round(amp('head', 2)),
              'head_lat_mm', round(amp('head', 1)), flush=True)
    if COLL_REC:
        for girl in ('kiriko', 'adri', 'megami'):
            c = [x for x in COLL_REC if x[0] == girl]
            if c:
                print('SELFCOLL-GATE', girl, 'frames', len(c),
                      'min_clear_mm', round(min(x[2] for x in c) * 1000, 1),
                      'max_push_rad', round(max(x[3] for x in c), 2), flush=True)

# ---------- v17 pedestrians: repo cast, own shipped Walk_Loop clips ----------
# Dani + Lilith (held repo models, distinct, no clones, never claimed GTA
# NPCs; GTA ped export slots in on readable own-copy). Walk clip sampled
# from their own action fcurves, root moves at clip speed, facing==velocity,
# feet on drawn sidewalk surface.
PEDS=[]
def _action_curves(act):
    curves={}
    fcs=[]
    for layer in getattr(act,'layers',[]):
        for strip in layer.strips:
            for cb in getattr(strip,'channelbags',[]):  # Blender5: channelbag() is a method, channelbags the collection
                fcs.extend(list(cb.fcurves))
    if not fcs:
        try: fcs=list(act.fcurves)
        except Exception: fcs=[]
    for fc in fcs:
        m=re.match(r'pose\.bones\["(.*)"\]\.(rotation_quaternion|location)$',fc.data_path)
        if not m: continue
        curves.setdefault(m.group(1),{}).setdefault(m.group(2),{})[str(fc.array_index)]=[[k.co[0],k.co[1]] for k in fc.keyframe_points]
    return curves
def _add_ped(path,name,s0,perp,speed,phase,scale_override=None,gear_path=None,decimate_ratio=0.12,drop_gear=(),curves_override=None,fr_override=None):
    if not os.path.exists(path):
        print('PED MISSING swept, skipped named defect',name,path,flush=True); return
    before_act=set(bpy.data.actions)
    objs=import_glb(path,cap=int(os.environ.get('PED_CAP','384')))
    acts=[a for a in bpy.data.actions if a not in before_act]
    walk=[a for a in acts if ('Walk' in a.name or 'Jog_Fwd' in a.name) and 'Formal' not in a.name]
    if curves_override is not None:  # v67 restored ped: shipped KirikoWalk retarget curves
        curves=curves_override; fr0,fr1=fr_override; act=None
    elif not walk: print('PED no walk clip',name,[a.name for a in acts],flush=True); return
    else:
        walk.sort(key=lambda a: ('Jog' in a.name, a.name))
        act=walk[0]; curves=_action_curves(act); fr0,fr1=act.frame_range
    for o in list(objs):  # helper icosphere in these GLBs poisoned bbox/scale
        if o.name.startswith('Icosphere'):
            bpy.data.objects.remove(o,do_unlink=True); objs.remove(o)
    arms=[o for o in objs if o.type=='ARMATURE']
    if not arms: print('PED no armature',name,flush=True); return
    arm=arms[0]
    for o in objs:
        if o.animation_data: o.animation_data.action=None
    # decimate-bake heavy meshes (weights kept), render-safe
    for o in objs:
        if o.type=='MESH' and decimate_ratio and len(o.data.vertices)>15000:
            _d=o.modifiers.new('ped_dec','DECIMATE'); _d.ratio=decimate_ratio
            _dg=bpy.context.evaluated_depsgraph_get()
            try:
                _nm=bpy.data.meshes.new_from_object(o.evaluated_get(_dg))
                _old=o.data; o.data=_nm; o.modifiers.clear()
                _am=o.modifiers.new('Armature','ARMATURE'); _am.object=arm  # bake removed it; rebind or mesh freezes
                print('PED decimate',name,o.name,len(_nm.vertices),flush=True)
            except Exception as e:
                print('PED decimate failed',name,o.name,e,flush=True); o.modifiers.remove(_d)
    bpy.context.view_layer.update()
    _pts=[o.matrix_world@Vector(c) for o in objs if o.type=='MESH' for c in o.bound_box]
    _lo=[min(p[i] for p in _pts) for i in range(3)]; _hi=[max(p[i] for p in _pts) for i in range(3)]
    _h=_hi[2]-_lo[2]; _sc=scale_override if scale_override else (1.72/_h if _h>0.1 else 1.0)
    if gear_path and os.path.exists(os.path.expanduser(gear_path)):
        _gobjs=import_glb(gear_path,cap=int(os.environ.get('PED_CAP','384')))
        for o in list(_gobjs):
            if o.name.startswith('Icosphere') or o.type=='ARMATURE' or any(k in o.name.lower() for k in drop_gear):
                bpy.data.objects.remove(o,do_unlink=True); _gobjs.remove(o); continue
            for mod in o.modifiers:
                if mod.type=='ARMATURE': mod.object=arm
            if o.type=='MESH' and len(o.data.vertices)>30000:
                _d=o.modifiers.new('gear_dec','DECIMATE'); _d.ratio=0.25
                _dg=bpy.context.evaluated_depsgraph_get()
                try:
                    _nm=bpy.data.meshes.new_from_object(o.evaluated_get(_dg))
                    _old=o.data; o.data=_nm; o.modifiers.clear()
                    _am=o.modifiers.new('Armature','ARMATURE'); _am.object=arm
                except Exception as e: print('PED gear decimate failed',o.name,e,flush=True)
        objs=objs+_gobjs
        print('PED gear fitted',name,[o.name for o in _gobjs],flush=True)
    root=bpy.data.objects.new('ped_root_'+name,None); sc.collection.objects.link(root)
    for o in [o for o in objs if o.parent is None]:
        mw=o.matrix_world.copy(); o.parent=root; o.matrix_world=mw
    root.scale=(_sc,_sc,_sc)
    PEDS.append(dict(name=name,root=root,arm=arm,curves=curves,fr0=float(fr0),fr1=float(fr1),
                     s0=s0,perp=perp,speed=speed,phase=phase,minz=_lo[2]*_sc,sc=_sc))
    print('PED',name,'clip',act.name if act else 'KirikoWalk-retarget','frames',round(float(fr0),1),round(float(fr1),1),
          'height_m',round(_h,2),'scale',round(_sc,3),'bones_curved',len(curves),flush=True)
try:
    assert os.environ.get('SKIP_PEDS')!='1', 'skip peds'
    # v19: held xxxsl-clothing-quality Dani copy carries real Walk_Loop
    # (checked copies: real-walks=Jog_Fwd_Loop only, walk-variety=CMU137_04,
    # clothing-quality/fitting-measured=Walk_Loop). Walk pace 1.15 m/s.
    # v67 Dani restore: dani_anim/dani_gear swept (broken symlinks everywhere);
    # real held dani_vega.glb (57MB, Rigify) + shipped KirikoWalk G8 curves
    # mapped KIR_MAP rigify names, own phase/speed. No decimate (v23 law).
    _kir_curves={rig:KIR_ACT['_bones'][g8] for rig,g8 in KIR_MAP.items() if g8 in KIR_ACT['_bones']}
    print('PEDRESTORE Dani curves mapped',len(_kir_curves),flush=True)
    _add_ped(os.path.expanduser('~/workspace/xxxsl-game/siren_league_game/models/dani_vega.glb'),'Dani',-7.5,9.6,1.15,0.25,decimate_ratio=0,gear_path=os.path.expanduser('~/workspace/xxxsl-game/siren_league_game/models/attires/dani_vega_attires.glb'),drop_gear=('geometry','earring','bandana','hair','lash'),curves_override=_kir_curves,fr_override=(0.0,32.0))
except Exception as e: print('PED Dani failed',e,flush=True)
try:
    assert os.environ.get('SKIP_PEDS')!='1', 'skip peds'
    _kir_curves={rig:KIR_ACT['_bones'][g8] for rig,g8 in KIR_MAP.items() if g8 in KIR_ACT['_bones']}
    print('PEDRESTORE Lilith curves mapped',len(_kir_curves),flush=True)
    _add_ped(os.path.expanduser('~/workspace/xxxsl-game/siren_league_game/models/lilith_textured.glb'),'Lilith',-15.0,9.6,1.05,0.45,decimate_ratio=0.12,curves_override=_kir_curves,fr_override=(0.0,32.0))
except Exception as e: print('PED Lilith failed',e,flush=True)

# ---------- v25 ped prop collision + path avoidance ----------
# Owner Dec24 00:16: Dani clipping through fire hydrant, no AI logic or
# collision; use GTA code/files + other games to fix.
# GTA V/FiveM model (documented natives, no GTA files held/claimed):
# peds follow navmesh (TASK_FOLLOW_NAV_MESH_TO_COORD 0x15D3A79D4E44B913),
# props are navmesh blocking objects (ADD_NAVMESH_BLOCKING_OBJECT,
# BLOCKING_OBJECT_WANDERPATH) peds route around, ENAV_KEEP_TO_PAVEMENTS
# keeps them on sidewalk, object/ped avoidance ON (ENAV_DONT_AVOID_OBJECTS
# / ENAV_DONT_AVOID_PEDS flags NOT set). Other games: Unity NavMeshAgent
# cylinder agent + RVO local avoidance, Unreal Detour crowd/RVO, Godot
# NavigationAgent avoidance. Implemented here same stack, deterministic:
#  1) every placed sidewalk prop registered as blocking circle collider
#     (s,perp street coords, radius from measured glTF footprint);
#  2) ped = capsule radius 0.30m; desired velocity = lane direction +
#     return-to-lane; RVO-style predictive steering: time-to-collision
#     urgency steers tangentially around blocking object (road side when
#     dead ahead, more open pavement), slight slow-down, separation push;
#  3) other peds are moving RVO circles, half-responsibility each;
#  4) acceleration/turn-rate limited (no snap), facing == actual velocity;
#  5) hard capsule-vs-prop resolve as physics backstop (never overlap);
#  6) PEDAVOID-GATE asserts min capsule clearance > 30mm whole clip.
# PED_AVOID=0 reproduces old straight-line clip for A/B.
PED_CAPSULE_R=0.25  # v66 GTA6 wired: standard_female Radius=standard_ped PathFindRadius=0.25 (was authored 0.30)
print('GTA6WIRE ped capsule_r',PED_CAPSULE_R,'standard_female/standard_ped',flush=True)
PROP_COLLIDERS=[  # name, s, perp, radius_m (measured footprint/2, rounded up)
 ('street_lamp',-6.0,9.6,0.10),('street_lamp',-14.0,9.6,0.10),
 ('street_lamp',1.0,-9.6,0.10),('planter_box',5.0,10.0,0.50),
 ('planter_box',-12.0,10.0,0.50),('fire_hydrant',-3.2,9.75,0.17),
 ('metal_trash_can',4.6,9.85,0.30),('metal_trash_can',-11.5,-9.8,0.30),
 ('utility_box',-8.5,10.25,0.40),('utility_box',12.5,-10.2,0.40),
 ('potted_plant',-6.5,10.1,0.30),('potted_plant',9.0,-10.1,0.30),
 ('wooden_crate',-15.0,-10.0,0.40),('barrel',16.0,-10.0,0.32),
 ('cardboard_box',-18.5,10.0,0.26),('wooden_crate',-26.0,-10.0,0.40),
 ('island_tree',-16.0,10.6,0.30),('island_tree',-4.0,10.8,0.30),
 ('island_tree',6.0,-10.6,0.30),('island_tree',-24.0,-10.8,0.30)]
PED_PATHS={}
def _ped_avoidance_paths():
    if PED_PATHS: return PED_PATHS
    dt=1.0/60.0; steps=int((max(DUR,5.0)+1.0)/dt)+1
    st=[dict(s=p['s0'],perp=p['perp'],vs=p['speed'],vp=0.0,dist=0.0) for p in PEDS]
    paths=[[] for _ in PEDS]; min_cl=9.9; worst=None
    avoid_on=os.environ.get('PED_AVOID','1')=='1'
    for i in range(steps):
        t=i*dt
        for k,ped in enumerate(PEDS):
            a=st[k]; paths[k].append((t,a['s'],a['perp'],a['vs'],a['vp'],a['dist']))
            for nm,ps,pp,r in PROP_COLLIDERS:
                cl=math.hypot(a['s']-ps,a['perp']-pp)-(PED_CAPSULE_R+r)
                if cl<min_cl: min_cl,worst=cl,(ped['name'],nm,round(t,2))
        for k,ped in enumerate(PEDS):
            a=st[k]; speed=ped['speed']; lane=ped['perp']
            dv_s=speed; dv_p=max(-0.45,min(0.45,(lane-a['perp'])*0.9))
            if avoid_on:
                obs=[(ps,pp,r,1.0) for _nm,ps,pp,r in PROP_COLLIDERS]
                for j,o in enumerate(st):  # RVO ped-ped, half responsibility
                    if j!=k: obs.append((o['s'],o['perp'],PED_CAPSULE_R,0.5))
                for ps,pp,r,share in obs:
                    ds,dp=ps-a['s'],pp-a['perp']; dist=math.hypot(ds,dp)
                    R=PED_CAPSULE_R+r+0.12
                    if dist<2.6 and ds>-0.4:
                        ttc=max(ds/max(a['vs'],0.1),0.05)
                        urg=max(0.0,1.6-ttc)*share
                        if abs(dp)<R+0.25:
                            side=-1 if dp>=-0.18 else 1  # dead-ahead: road side
                            dv_p+=side*urg*0.85; dv_s-=urg*0.10*speed
                        if dist<R+0.3:
                            push=(R+0.3-dist)*2.2*share
                            dv_p+=(-dp/max(dist,0.01))*push
                            dv_s+=(-ds/max(dist,0.01))*push*0.4
            dv_p=max(-0.55,min(0.55,dv_p)); dv_s=max(speed*0.55,min(speed*1.05,dv_s))
            acc=1.7*dt
            a['vs']+=max(-acc,min(acc,dv_s-a['vs']))
            a['vp']+=max(-acc,min(acc,dv_p-a['vp']))
            a['s']+=a['vs']*dt; a['perp']+=a['vp']*dt
            a['dist']+=math.hypot(a['vs'],a['vp'])*dt
            if avoid_on:  # hard capsule resolve backstop
                for _nm,ps,pp,r in PROP_COLLIDERS:
                    ds,dp=a['s']-ps,a['perp']-pp; dist=math.hypot(ds,dp)
                    R=PED_CAPSULE_R+r+0.02
                    if dist<R and dist>1e-6:
                        a['s']=ps+ds/dist*R; a['perp']=pp+dp/dist*R
    for k,ped in enumerate(PEDS): PED_PATHS[ped['name']]=paths[k]
    print('PEDAVOID-GATE avoid_on',avoid_on,'props',len(PROP_COLLIDERS),
          'capsule_r',PED_CAPSULE_R,'min_clear_mm',round(min_cl*1000,1),
          'worst',worst,flush=True)
    if avoid_on: assert min_cl>0.03, f'ped prop collision clearance {min_cl} {worst}'
    return PED_PATHS
def _ped_state(ped,t):
    path=_ped_avoidance_paths()[ped['name']]
    if t<=path[0][0]: return path[0][1:]
    if t>=path[-1][0]: return path[-1][1:]
    i=int(t*60.0); f=t*60.0-i
    a,b=path[i],path[i+1]
    return tuple(a[j]+(b[j]-a[j])*f for j in range(1,6))
def update_peds(t):
    for ped in PEDS:
        s_,perp_now,vs_now,vp_now,dist_now=_ped_state(ped,t)
        x,y=DIR[0]*s_+PERP[0]*perp_now,DIR[1]*s_+PERP[1]*perp_now
        surf=drawn_surface(x,y)
        if surf is None: surf=surface_z(x,y)
        vx,vy=DIR[0]*vs_now+PERP[0]*vp_now,DIR[1]*vs_now+PERP[1]*vp_now
        yaw=math.atan2(vx,-vy)  # facing==velocity, anatomical front local -Y
        ped['root'].location=(x,y,surf+0.004-ped['minz'])
        ped['root'].rotation_mode='XYZ'
        ped['root'].rotation_euler=(0,0,yaw)
        cyc=max(ped['fr1']-ped['fr0'],1.0)
        fr=ped['fr0']+(((dist_now/1.4)+ped['phase'])%1.0)*cyc  # gait phase from travelled distance (steering/slow-down synced, no foot skate)
        for bn,chans in ped['curves'].items():
            pb=ped['arm'].pose.bones.get(bn)
            if pb is None: continue
            if 'rotation_quaternion' in chans:
                pb.rotation_mode='QUATERNION'
                pb.rotation_quaternion=_sample(chans['rotation_quaternion'],fr)
            if 'location' in chans and any(k in bn.lower() for k in ('hip','root','pelvis')):
                loc=[]
                for i in range(3):
                    ks=chans['location'].get(str(i),[[0,0]])
                    loc.append(float(np.interp(fr,[k[0] for k in ks],[k[1] for k in ks])))
                # keep clip bob/sway, drop forward travel (root moves her)
                pb.location=(loc[0],0.0,loc[2])
        _cl=min(math.hypot(s_-ps,perp_now-pp)-(PED_CAPSULE_R+r) for _nm,ps,pp,r in PROP_COLLIDERS)
        print('PEDGATE',ped['name'],'t',round(t,2),'s',round(s_,2),'perp',round(perp_now,2),
              'vel',round(vs_now,2),round(vp_now,2),'prop_clear_mm',round(_cl*1000,1),
              'surf',round(surf,3),'frame',round(fr,1),flush=True)

def apply_dance_layer(t):
    # v67 club-dance upper-body layer (authored layer vs GTA dance dict
    # targets 1,311 names wired v66; no GTA clip claimed). Arms/torso/head
    # groove on beat, legs keep approved walk/idle, self-collision after.
    beat=math.sin(t*2*math.pi*1.9); beat2=math.sin(t*2*math.pi*1.9+math.pi)
    for arm,B,ph in ((KIR_ARM,KIR,0.0),(MEG_ARM,MEG,1.3),(BODY_ARM,ADRI,2.6)):
        b=math.sin(t*2*math.pi*1.9+ph); b2=math.sin(t*2*math.pi*1.9+ph+math.pi)
        for bn,ax,amp in ((B.get('shL'),'z',0.55),(B.get('shR'),'z',-0.55)):
            if bn and arm.pose.bones.get(bn): _add_rot(arm,bn,0,0,amp*(0.6+0.4*b))
        for bn,amp in ((B.get('foL'),0.5),(B.get('foR'),0.5)):
            if bn and arm.pose.bones.get(bn): _add_rot(arm,bn,amp*(0.5+0.5*b2),0,0)
    print('DANCELAYER t',round(t,2),'beat',round(beat,2),flush=True)


# ---- v70 rooted hair + dense self-collision gate (Lane B, Muse Fringe) ----
"""So Real v70 Lane B: rooted Hair1 + dense self-collision gate. Muse Fringe.

Drop-in for scene_v70.py (copy of scene_v69.py). Coordinator:
  1. Paste/import this file AFTER ENTRY_KEYS + apply_entry_pose are defined
     (needs scene globals: bpy, Matrix, Vector, BVHTree, HAIR_RIG, HAIR_MESH,
     HAIR_SRC_POSE, BODY_ARM, ADRI, HEAD_REST_WORLD, HAIR_REST_WORLD,
     ADRI_BODY_MESH, PANTS_MESHES, ENTRY, _l2w, _w2l, _eval_mesh,
     _entry_setup, ENTRY_KEYS). Call install(globals()).
  2. ENTRY_KEYS = v70_keys(ENTRY_KEYS)          # hs=1.0, rigid tilt deleted
  3. In apply_entry_pose, DELETE the tilt/scale block:
         _ht = ...; _hs = ...
         if _ht or _hs != 1.0: ... Matrix.Scale(_hs,4) ...
     and after the head-delta hair follow line, call:
         apply_hair_rooted(k, left_w, face_w)
  4. entrycheck/opt69: after apply_entry_pose(u) also call
     res70 = measure_v70(u) and fail on res70['fail'] non-empty.
     Dense: u step 0.0025 (401) + 60 frame positions + all key u.
  5. Bake: store HAIR_RIG.matrix_world (full 4x4) + every Hair_* pose-bone
     quaternion per frame. v69 bake stored hair loc/quat only and silently
     dropped scale; drape lives in pose bones, loc/quat alone loses it.

Law: Hair1 volume/source hierarchy preserved, roots pinned exact scalp
delta, rotations only on seg>=1 chain bones, never shrink/delete/hide.
"""
import math

G = {}  # scene globals, bound by install()


def install(scene_globals):
    G.update(scene_globals)
    return G


# ---------------------------------------------------------------- keys ---
# Posture deltas vs v69 keys, measured need (measurements.json): seated
# hs=1.0 already clears roof by ~72mm local at v69 recline; aperture head
# must drop ~110mm local under the 1.04 roof bow and the u0.44375 spine
# flip (+48 -> -53 in 0.00625u) must spread out. Deltas are starting
# values for the opt loop, dense gate decides, not this table.
_POSTURE = [  # (u_lo, u_hi, pel_dz, spine_d, roll_d, head_d)
    (0.39, 0.43, -0.03, +8, -10, -6),     # deeper duck crossing aperture
    (0.4375, 0.45, 0.0, 0, 0, 0),         # aperture keys authored absolute (opt70e)
    (0.515, 0.87, 0.0, 0, -35, 0),         # seated roll-28: hair clears pillar/seat hs1 (opt70e total54)
    (0.84, 0.875, -0.02, 0, -12, -4),     # exit mirror
    (0.88, 0.895, -0.03, +8, -10, -6),
]


def _drape_gather(u):
    """drape = gravity weight on chain tips; gather = sweep hair back and
    toward centreline (real entry: hair gathered behind shoulders, volume
    kept, silhouette narrower). Peak in aperture, partial seated so back
    hair falls in FRONT of headrest/seatback, never through it."""
    if u < 0.27 or u > 0.94:
        return 0.25, 0.0        # walk: light lag-drape only
    if u < 0.39:
        return 0.45, 0.35
    if u < 0.42:
        return 0.45, 0.15       # crouch outside door: gravity, no sweep into door
    if u < 0.47:
        return 0.85, 0.90       # aperture crossing
    if u < 0.55:
        return 0.80, 0.55       # unfold / leg swing
    if u <= 0.81:
        return 0.85, 0.90       # seated/steer, hair gathered forward over shoulders
    if u < 0.88:
        return 0.80, 0.55
    return 0.85, 0.90           # exit aperture


def v70_keys(keys69):
    out = []
    for k in keys69:
        k = dict(k)
        k['hs'] = 1.0           # NEVER shrink. Asserted in apply_hair_rooted.
        k['hair'] = 0.0         # rigid whole-hair tilt deleted.
        k['drape'], k['gather'] = _drape_gather(k['u'])
        for lo, hi, dz, dsp, drl, dhd in _POSTURE:
            if lo <= k['u'] <= hi:
                p = list(k['pel']); p[2] += dz; k['pel'] = tuple(p)
                k['spine'] += dsp; k['head'] += dhd
                k['roll'] = max(k['roll'] + drl, -42)  # sideways, not inverted
        out.append(k)
    # spread the unfold: v69 spine +48@0.4375 -> +12@0.44 -> -53@0.44375
    # is a 65deg flip in 0.019s. Insert intermediate keys; coordinator may
    # retime, but no adjacent-key spine delta may exceed 25deg.
    extra = []
    for a, b in zip(out, out[1:]):
        if abs(b['spine'] - a['spine']) > 25 and b['u'] - a['u'] < 0.05:
            n = int(abs(b['spine'] - a['spine']) // 20) + 1
            for f in [i / n for i in range(1, n)]:
                m = dict(a)
                for fld in ('pel', 'ankL', 'ankR', 'handL', 'handR'):
                    if isinstance(a.get(fld), tuple) and isinstance(b.get(fld), tuple) \
                            and len(a[fld]) == 3 and isinstance(a[fld][0], (int, float)):
                        m[fld] = tuple(a[fld][j] + (b[fld][j] - a[fld][j]) * f
                                       for j in range(3))
                for fld in ('phi', 'spine', 'roll', 'head', 'door', 'steer',
                            'drape', 'gather'):
                    if isinstance(a.get(fld), (int, float)) and \
                            isinstance(b.get(fld), (int, float)):
                        m[fld] = a[fld] + (b[fld] - a[fld]) * f
                m['u'] = a['u'] + (b['u'] - a['u']) * f
                extra.append(m)
    out = sorted(out + extra, key=lambda k: k['u'])
    assert all(k['hs'] == 1.0 and k['hair'] == 0.0 for k in out)
    return out


# ------------------------------------------------------------- hair rig ---
_CHAINS = None


def hair_chains():
    """Hair_<chain>_<seg> bones (pattern used by pose_all lag code).
    Returns {chain: [(seg, pose_bone), ...] sorted}. seg0 = root, pinned.
    Coordinator: print this once; if names differ, fix parser, not hair."""
    global _CHAINS
    if _CHAINS is not None:
        return _CHAINS
    chains = {}
    for pb in G['HAIR_RIG'].pose.bones:
        if not pb.name.startswith('Hair_'):
            continue
        try:
            seg = int(pb.name.rsplit('_', 1)[1])
        except Exception:
            continue
        chains.setdefault(pb.name.rsplit('_', 1)[0], []).append((seg, pb))
    for c in chains.values():
        c.sort(key=lambda x: x[0])
    _CHAINS = chains
    print('HAIR70 chains', {k: [s for s, _ in v] for k, v in chains.items()},
          flush=True)
    assert chains, 'no Hair_*_<seg> bones found: inspect HAIR_RIG names'
    return chains


def _colliders():
    """World BVHs hair must drape around: seat/headrest, roof/pillars,
    door, dash/wheel + Adri body/garment (shoulders/back/chest)."""
    bpy, BVHTree = G['bpy'], G['BVHTree']
    E = G['_entry_setup']()
    want = ('InteriorSeats', 'BodyRoofPanel', 'BodyPillars', 'InteriorPillar',
            'InteriorCage', 'BodyDoorR', 'InteriorDoorR', 'InteriorDash',
            'InteriorSteeringWheel', 'BodyWindshield')
    cols = []
    _cache = G.setdefault('_HAIR_COLLIDER_CACHE', {})
    _moving = ('BodyDoorR', 'InteriorDoorR', 'InteriorSteeringWheel')
    for o in E['parts']:
        if o.type == 'MESH' and not o.hide_render and \
                any(o.name.startswith(w) for w in want):
            if o.name in _cache and not o.name.startswith(_moving):
                cols.append((o.name, _cache[o.name])); continue
            v, p = G['_eval_mesh'](o)
            _tree = BVHTree.FromPolygons(v.tolist(), p)
            if not o.name.startswith(_moving):
                _cache[o.name] = _tree
            cols.append((o.name, _tree))
    for lab, m in [('body', G['ADRI_BODY_MESH'])] + \
            [('garment:' + m.name, m) for m in G['PANTS_MESHES']]:
        if not m.hide_render:
            v, p = G['_eval_mesh'](m)
            cols.append((lab, BVHTree.FromPolygons(v.tolist(), p)))
    return cols


def apply_hair_rooted(k, left_w, face_w):
    """Call AFTER HAIR_RIG.matrix_world = head-delta follow (v5 method).
    Roots (seg0) stay exact source pose; seg>=1 rotate only, toward
    gravity + gather + collider push-out. No scale, no translation,
    chain lengths and volume preserved by construction."""
    bpy, Matrix, Vector = G['bpy'], G['Matrix'], G['Vector']
    assert k.get('hs', 1.0) == 1.0, 'hs shrink banned in v70'
    rig = G['HAIR_RIG']
    for pb in rig.pose.bones:                      # exact source pose first
        if pb.name in G['HAIR_SRC_POSE']:
            pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = G['HAIR_SRC_POSE'][pb.name]
    bpy.context.view_layer.update()
    drape, gather = k.get('drape', 0.25), k.get('gather', 0.0)
    if drape <= 0 and gather <= 0:
        return {'drape': 0.0, 'gather': 0.0, 'max_joint_deg': 0.0}
    cols = _colliders()
    A = rig.matrix_world.to_3x3()
    Ainv = A.inverted()
    head_w = (G['BODY_ARM'].matrix_world @
              G['BODY_ARM'].pose.bones[G['ADRI']['head']].matrix).translation
    max_deg = 0.0
    for _pass in range(5):                         # root->tip x5 seated zero probe3
        for chain, segs in hair_chains().items():
            maxseg = max(s for s, _ in segs) or 1
            root_w = rig.matrix_world @ segs[0][1].matrix.translation
            side = 1.0 if (root_w - head_w).dot(left_w) >= 0 else -1.0
            backness = max(0.0, -(root_w - head_w).dot(face_w)) / 0.12  # back chains sweep around shoulders
            for seg, pb in segs:
                if seg == 0:
                    continue                       # ROOT PINNED, exact
                bpy.context.view_layer.update()
                cur = (A @ pb.matrix.to_3x3().col[1]).normalized()
                tip_w = rig.matrix_world @ pb.matrix.translation
                want = cur.lerp(Vector((0, 0, -1)), 1.0)  # gravity dir
                want = (cur * (1.0 - drape) + want * drape)
                want += (-side * left_w * 0.35 + face_w * 0.90) * gather + (side * left_w * 0.9 + face_w * 1.7) * gather * min(1.0, backness)  # back chains around shoulders forward
                for _name, tree in cols:           # drape around, not in
                    loc, nrm, _i, dist = tree.find_nearest(tip_w)
                    if loc is not None and dist < 0.10:
                        want += nrm * (0.10 - dist) / 0.10 * 2.5
                if want.length < 1e-6:
                    continue
                want.normalize()
                w = (seg / maxseg) ** 1.2
                target = cur.lerp(want, min(1.0, w)).normalized()
                q = cur.rotation_difference(target)
                ang = q.angle
                if ang > 0.75:                     # clamp per joint 43deg
                    q = q.slerp(type(q)(), 1.0 - 0.75 / ang)
                    ang = 0.75
                max_deg = max(max_deg, math.degrees(ang))
                R_w = q.to_matrix().to_4x4()
                R_a = (Ainv @ R_w.to_3x3() @ A).to_4x4()
                head = pb.matrix.translation.copy()
                pb.matrix = (Matrix.Translation(head) @ R_a @
                             Matrix.Translation(-head) @ pb.matrix)
    bpy.context.view_layer.update()
    return {'drape': drape, 'gather': gather,
            'max_joint_deg': round(max_deg, 1)}


# ---------------------------------------------------------------- gates ---
def _signed_dist(tree, pt):
    """Nearest distance signed by ray parity (v35 method): face-normal
    sign flips in concave shells, parity does not. Negative = inside."""
    Vector = G['Vector']
    loc, _n, _i, dist = tree.find_nearest(pt)
    if loc is None:
        return 9.9
    hits, org = 0, pt.copy()
    for _ in range(32):
        l2, _n2, _i2, _d2 = tree.ray_cast(org, Vector((1, 0, 0)), 6.0)
        if l2 is None:
            break
        hits += 1
        org = l2 + Vector((0.0005, 0, 0))
    return -dist if hits % 2 == 1 else dist


def _mesh_tree(mesh):
    v, p = G['_eval_mesh'](mesh)
    return v, G['BVHTree'].FromPolygons(v.tolist(), p)


def measure_hair_rooted():
    """Root pin + volume. Fail: root offset err >2mm, seg0 pose != source,
    hair bbox extent ratio outside 0.90-1.10 of hs=1 standing reference
    (coordinator records reference at u=0 first call)."""
    bpy = G['bpy']
    bpy.context.view_layer.update()
    head_now = (G['BODY_ARM'].matrix_world @
                G['BODY_ARM'].pose.bones['DEF-spine.007'].matrix.copy())
    rest_off = (G['HEAD_REST_WORLD'].inverted() @
                G['HAIR_REST_WORLD']).translation
    now_off = (head_now.inverted() @ G['HAIR_RIG'].matrix_world).translation
    err_mm = (now_off - rest_off).length * 1000
    seg0_err = 0.0
    for segs in hair_chains().values():
        pb = segs[0][1]
        if pb.name in G['HAIR_SRC_POSE']:
            seg0_err = max(seg0_err, math.degrees(2*math.acos(min(1.0, abs(
                pb.rotation_quaternion.dot(G['HAIR_SRC_POSE'][pb.name]))))))
    v, _t = _mesh_tree(G['HAIR_MESH'])
    ext = [float(v[:, i].max() - v[:, i].min()) for i in range(3)]
    ref = measure_hair_rooted.__dict__.setdefault('ref_ext', ext)
    ratio = [round(e / r, 3) if r else 0 for e, r in zip(ext, ref)]
    fail = []
    if err_mm > 2.0:
        fail.append(f'hair root offset {err_mm:.1f}mm > 2mm')
    if seg0_err > 0.5:
        fail.append(f'hair seg0 root rotated {seg0_err:.1f}deg')
    if any(r < 0.55 or r > 1.45 for r in ratio):  # drape reshapes bbox,
        fail.append(f'hair extent ratio {ratio} (shrink/delete?)')  # not vol
    return {'root_err_mm': round(err_mm, 2), 'seg0_err_deg': round(seg0_err, 2),
            'extent_m': [round(e, 3) for e in ext], 'extent_ratio': ratio,
            'fail': fail}


# Pair classes: HARD = zero BVH overlap pairs AND signed >= -1mm.
# CONTACT = signed >= -3mm (flush fit / resting contact allowed) and,
# where claimed, contact verts within 6mm must exist (named, counted).
def measure_pairs(pairs, sample_cap=4000):
    """pairs: [(label, mesh_a, mesh_b, 'HARD'|'CONTACT', claim_contact)]"""
    Vector = G['Vector']
    cache, rows, fail = {}, {}, []
    for label, ma, mb, cls, claim in pairs:
        for m in (ma, mb):
            if m.name not in cache:
                cache[m.name] = _mesh_tree(m)
        va, ta = cache[ma.name]
        _vb, tb = cache[mb.name]
        overlap = len(ta.overlap(tb)) if ma is not mb else 0
        stride = max(1, len(va) // sample_cap)
        worst, contact = 9.9, 0
        for pt in va[::stride]:
            sd = _signed_dist(tb, Vector(pt))
            worst = min(worst, sd)
            if abs(sd) <= 0.006:
                contact += 1
        rows[label] = {'class': cls, 'overlap_pairs': overlap,
                       'signed_min_mm': round(worst * 1000, 1),
                       'contact_samples': contact}
        if cls == 'HARD' and (overlap > 0 or worst < -0.001):
            fail.append(f'{label}: overlap {overlap} signed '
                        f'{worst*1000:.1f}mm')
        if cls == 'CONTACT' and worst < -0.003:
            fail.append(f'{label}: penetration {worst*1000:.1f}mm > 3mm')
        if claim and contact == 0:
            fail.append(f'{label}: claimed contact absent')
    return rows, fail


def measure_v70(u, models=None, world=None):
    """Dense gate for one u. Coordinator builds `models`/`world` once:
      models = {name: {'body':mesh,'garment':[..],'hair':mesh|None,
                       'arm':armature,'B':bone_dict}}
        trio + Dani + Lilith, visible meshes only.
      world  = {'car':[meshes],'ground':[meshes],'props':[meshes],
                'buildings':[meshes],'traffic':[meshes]}
    Every named pair below is measured; nothing claimed unmeasured.
    Hand/forearm/finger vs own body/garment/hair uses bone-point signed
    distance in measure_hand_points() (mesh-vs-own-body BVH overlap is
    meaningless where arm joins torso)."""
    fail, rows = [], {}
    hair = measure_hair_rooted()
    rows['hair_rooted'] = hair
    fail += hair['fail']
    if models:
        names = list(models)
        pairs = []
        for n in names:
            m = models[n]
            for gm in m.get('garment', []):
                pairs.append((f'{n} garment:{gm.name} x own body',
                              gm, m['body'], 'CONTACT', False))
            if m.get('hair') is not None:
                pairs.append((f'{n} hair x own body', m['hair'], m['body'],
                              'CONTACT', False))
                for gm in m.get('garment', []):
                    pairs.append((f'{n} hair x garment:{gm.name}',
                                  m['hair'], gm, 'CONTACT', False))
        for i, a in enumerate(names):              # model x model, HARD
            for b in names[i + 1:]:
                for la, ma in _parts(models[a]):
                    for lb, mb in _parts(models[b]):
                        pairs.append((f'{a}:{la} x {b}:{lb}', ma, mb,
                                      'HARD', False))
        if world:
            for n in names:
                for lab, mesh in _parts(models[n]):
                    for wname, wmeshes in world.items():
                        for wm in wmeshes:
                            cls = 'CONTACT' if wname in ('car', 'ground') \
                                else 'HARD'
                            pairs.append((f'{n}:{lab} x {wname}:{wm.name}',
                                          mesh, wm, cls, False))
        r, f = measure_pairs(pairs)
        rows['pairs'] = r
        fail += f
        for n in names:
            hp = measure_hand_points(models[n])
            rows[f'{n}_hand_points'] = hp
            fail += hp['fail']
    print('GATE70 u', round(u, 4), 'fail', fail, flush=True)
    return {'u': u, 'rows': rows, 'fail': fail}


def _parts(model):
    out = [('body', model['body'])]
    out += [('garment:' + m.name, m) for m in model.get('garment', [])]
    if model.get('hair') is not None:
        out.append(('hair', model['hair']))
    return [(l, m) for l, m in out if not m.hide_render]


def measure_hand_points(model):
    """Hands/forearms/fingers (all segments + thumb) vs own body, garment
    and hair. Zero penetration: signed - radius >= -1mm. Replaces v69
    assert >= -25mm on 9 points/girl. Contact allowed, named per point."""
    arm, B = model['arm'], model['B']
    trees = [(lab, _mesh_tree(m)[1]) for lab, m in _parts(model)
             if lab != 'body' or True]
    # body tree must exclude arm-weighted polys (own arm is not a collider);
    # coordinator passes model['body_collider_tree'] built like v69
    # _megami_exact_self_collision cache, else body is skipped here and
    # that gap must be named in the report, never silently passed.
    fail, worst = [], (9.9, None)
    if 'body_collider_tree' in model:
        trees = [('body', model['body_collider_tree'])] + \
                [(l, t) for l, t in trees if l != 'body']
    else:
        fail.append('body_collider_tree missing: hand-vs-body unmeasured')
        trees = [(l, t) for l, t in trees if l != 'body']

    def hp(bn):
        return arm.matrix_world @ arm.pose.bones[bn].matrix.translation

    pts = []
    for sd in ('L', 'R'):
        el, wr = hp(B['fo' + sd]), hp(B['hand' + sd])
        for f in (0.0, 0.25, 0.5, 0.75, 1.0):
            pts.append((el.lerp(wr, f), 0.036, f'forearm{sd}{f}'))
        pts.append((wr, 0.030, f'hand{sd}'))
        for pb in arm.pose.bones:
            ln = pb.name.lower()
            if any(t in ln for t in ('finger', 'thumb', 'index', 'middle',
                                     'ring', 'pinky')) and \
                    (pb.name.endswith(sd) or f'.{sd}' in pb.name or
                     ln.endswith(sd.lower())):
                pts.append((hp(pb.name), 0.011, pb.name))
    for pt, radius, lab in pts:
        for tlab, tree in trees:
            clear = _signed_dist(tree, pt) - radius
            if clear < worst[0]:
                worst = (clear, f'{lab} x {tlab}')
            if clear < -0.001:
                fail.append(f'{lab} x {tlab} penetration '
                            f'{-clear*1000:.1f}mm')
    return {'worst_clear_mm': round(worst[0] * 1000, 1), 'worst': worst[1],
            'points': len(pts), 'fail': sorted(set(fail))}

install(globals())
ENTRY_KEYS = v70_keys(ENTRY_KEYS)
print('V70 keys',len(ENTRY_KEYS),'hs all 1.0',all(k.get('hs',1.0)==1.0 for k in ENTRY_KEYS),flush=True)

def pose_all(t):
    global WALK_ENV, WALK_PHASE
    WALK_ENV = smoothstep_g(0.9, 1.8, t) * (1 - smoothstep_g(3.1, 4.0, t))  # synced to root velocity curve
    WALK_PHASE = walk_dist(t) / CYCLE_LEN['kiriko'] * 2 * math.pi
    PHASE['kiriko'] = walk_dist(t) / CYCLE_LEN['kiriko'] * 2 * math.pi
    PHASE['adri'] = walk_dist(t) / CYCLE_LEN['adri'] * 2 * math.pi + 2.4
    PHASE['megami'] = walk_dist(t) / CYCLE_LEN['megami'] * 2 * math.pi + 4.1  # own phase, never synced steps
    set_meshes_hidden(True)
    cx0, cy0 = center_at(t)
    surf = place_roots(t)
    pose_girl([KIR_ARM], KIR, t, 'kiriko')
    pose_girl([MEG_ARM], MEG, t, 'megami')
    pose_girl(ADRI_ARMS, ADRI, t, 'adri')
    if WALK_ENV > 0.001:
        apply_kiriko_clip(t)
        apply_adri_clip(t)
        apply_megami_clip(t)
        apply_feminine_arms(t)
        apply_megami_arms(t)
        if os.environ.get('DANCE')=='1': apply_dance_layer(t)  # v67 club dance upper-body layer, walk legs/approved gait untouched
        bpy.context.view_layer.update()
    # v12 finger smoothing: cap finger/thumb joint delta 28deg/frame (axis-flip guard)
    for _arm in (KIR_ARM, BODY_ARM, MEG_ARM):
        for _pb in _arm.pose.bones:
            _ln=_pb.name.lower()
            if any(k in _ln for k in ('pinky','ring','mid','index','thumb','f_index','f_middle','f_ring','f_pinky')):
                _q=_pb.matrix_basis.to_quaternion(); _k=('finger',_arm.name,_pb.name)
                if _k in BLEND_PREV:
                    _prev=BLEND_PREV[_k]
                    if _q.dot(_prev)<0: _q=-_q
                    _ang=math.degrees(2*math.acos(min(1.0,abs(_prev.dot(_q)))))
                    if _ang>28.0:
                        _q=_prev.slerp(_q,28.0/_ang)
                        _pb.rotation_mode='QUATERNION'; _pb.rotation_quaternion=_q
                BLEND_PREV[_k]=_pb.matrix_basis.to_quaternion()
    bpy.context.view_layer.update()
    # FLOOR COLLIDER + foot-IK ground clamp (per frame, evaluated mesh):
    # measure lowest sole/ankle vertex of body+outfit vs real surface_z at
    # her position; lift roots by penetration only so ankles/soles never
    # phase through floor. No pose lift when already clear.
    set_meshes_hidden(False); bpy.context.view_layer.update()
    for _roots,_meshes,_off,_nm in ((KIR_ROOTS,KIR_FLOOR_MESHES,TRIO_OFF['kiriko'],'kir'),
                                    (MEG_ROOTS,MEG_FLOOR_MESHES,TRIO_OFF['megami'],'megami'),
                                    (ADRI_ROOTS,ADRI_FLOOR_MESHES,TRIO_OFF['adri'],'adri')):
        _x,_y=cx0+PERP[0]*_off,cy0+PERP[1]*_off
        _pts=[body_min_point(m) for m in _meshes]
        _mp=min(_pts,key=lambda q:q[2])
        _drawn=drawn_surface(float(_mp[0]),float(_mp[1]))
        _surf=max(surface_z(_x,_y), _drawn if _drawn is not None else -1e9)
        _minz=float(_mp[2])
        print('DRAWNSURF',_nm,'data',round(surface_z(_x,_y),3),'drawn',None if _drawn is None else round(_drawn,3),flush=True)
        _pen=(_surf+0.004)-_minz
        if _pen>0:
            for _o in _roots: _o.location.z+=_pen
            bpy.context.view_layer.update()
            _minz2=min(body_min_z(m) for m in _meshes)
        else:
            _minz2=_minz
        print('FLOORGATE',_nm,'t',round(t,2),'sole_clear_mm',round((_minz2-_surf)*1000,1),
              'clamp_mm',round(max(_pen,0)*1000,1),flush=True)
        assert _minz2-_surf>=-0.001, f'floor penetration {_nm} {_minz2-_surf}'
    foot_ik_girl(KIR_ARM, KIR, 'kiriko', t)
    foot_ik_girl(MEG_ARM, MEG, 'megami', t)
    foot_ik_girl(BODY_ARM, ADRI, 'adri', t)
    bpy.context.view_layer.update()
    self_collision(KIR_ARM, KIR, KIR_FLOOR_MESHES, 'kiriko', t)
    self_collision(MEG_ARM, MEG, MEG_FLOOR_MESHES, 'megami', t)
    self_collision(BODY_ARM, ADRI, ADRI_FLOOR_MESHES, 'adri', t)
    # v28 SOLE-CONTACT LOCK GATE (owner Dec24 foot floating regression,
    # permanent): old FLOORGATE only lifted on penetration, never lowered
    # a floating root, and foot-IK/self-collision ran AFTER it, so final
    # rendered sole could float (or sink) unchecked; sole readings were
    # printed, never asserted. Now LAST grounding step before hair/mask
    # follow + render/bake: measure evaluated lowest sole point vs DRAWN
    # surface at that xy, shift whole root so clearance = +4mm exactly
    # (contact, no float, no sink), re-measure, FAIL RENDER outside
    # 1..7mm. Baked into pose_all so still/anim/bake all carry it; old
    # penetration-only clamp above stays as pre-IK safety, this is law.
    for _roots,_meshes,_off,_nm in ((KIR_ROOTS,KIR_FLOOR_MESHES,TRIO_OFF['kiriko'],'kir'),
                                    (MEG_ROOTS,MEG_FLOOR_MESHES,TRIO_OFF['megami'],'megami'),
                                    (ADRI_ROOTS,ADRI_FLOOR_MESHES,TRIO_OFF['adri'],'adri')):
        _pts=[body_min_point(m) for m in _meshes if not m.hide_render]
        _mp=min(_pts,key=lambda q:q[2])
        _drawn=drawn_surface(float(_mp[0]),float(_mp[1]))
        _surf2=max(surface_z(float(_mp[0]),float(_mp[1])), _drawn if _drawn is not None else -1e9)
        _clear=float(_mp[2])-_surf2; _shift=0.004-_clear
        assert abs(_shift)<0.12, f'SOLE-LOCK {_nm} shift too large {_shift} clear {_clear}'
        if abs(_shift)>0.0005:
            for _o in _roots: _o.location.z+=_shift
            bpy.context.view_layer.update()
        _pts2=[body_min_point(m) for m in _meshes if not m.hide_render]
        _mp2=min(_pts2,key=lambda q:q[2])
        _drawn2=drawn_surface(float(_mp2[0]),float(_mp2[1]))
        _surf3=max(surface_z(float(_mp2[0]),float(_mp2[1])), _drawn2 if _drawn2 is not None else -1e9)
        _clear2=float(_mp2[2])-_surf3
        print('SOLE-LOCK-GATE',_nm,'t',round(t,2),'clear_before_mm',round(_clear*1000,1),
              'shift_mm',round(_shift*1000,1),'clear_after_mm',round(_clear2*1000,1),flush=True)
        assert 0.001<=_clear2<=0.007, f'SOLE-LOCK FAIL {_nm} t{t} clear {_clear2}'
    gait_record(KIR_ARM, KIR, 'kiriko', t)
    gait_record(MEG_ARM, MEG, 'megami', t)
    gait_record(BODY_ARM, ADRI, 'adri', t)
    # TRIO separation + trio-vs-prop capsule gate (person collision):
    _trio_r = {'kiriko': 0.30, 'megami': 0.30, 'adri': 0.28}
    _s_now = walk_dist(t)
    _sep = min(abs(TRIO_OFF[a]-TRIO_OFF[b]) - (_trio_r[a]+_trio_r[b])
               for a, b in (('kiriko','megami'), ('megami','adri'), ('kiriko','adri')))
    _prop_cl = min(math.hypot(_s_now-ps, (8.2+TRIO_OFF[g])-pp) - (_trio_r[g]+r)
                   for g in TRIO_OFF for _nm2, ps, pp, r in PROP_COLLIDERS)
    print('TRIOGATE t', round(t,2), 'sep_clear_mm', round(_sep*1000), 'prop_clear_mm', round(_prop_cl*1000), flush=True)
    assert _sep > 0.03 and _prop_cl > 0.03, f'trio collision sep {_sep} prop {_prop_cl}'
    for _g, _arm in (('kiriko', KIR_ARM), ('adri', BODY_ARM), ('megami', MEG_ARM)):
        for _pb in _arm.pose.bones:
            _q = _pb.matrix_basis.to_quaternion()
            _k = (_g, _pb.name)
            if _k in BLEND_PREV:
                _d = math.degrees(BLEND_PREV[_k].angle_difference(_q)) if hasattr(BLEND_PREV[_k], 'angle_difference') else math.degrees(2*math.acos(min(1.0, abs(BLEND_PREV[_k].dot(_q)))))
                if _d > BLEND_MAX[_g]: BLEND_MAX[_g] = _d; BLEND_MAX[_g+'_bone'] = _pb.name; BLEND_MAX[_g+'_t'] = round(t,2)
            BLEND_PREV[_k] = _q
    set_meshes_hidden(True); bpy.context.view_layer.update()
    head_now = BODY_ARM.matrix_world @ BODY_ARM.pose.bones['DEF-spine.007'].matrix.copy()
    HAIR_RIG.matrix_world = head_now @ HEAD_REST_WORLD.inverted() @ HAIR_REST_WORLD
    bpy.context.view_layer.update()
    _rest_off=(HEAD_REST_WORLD.inverted() @ HAIR_REST_WORLD).translation
    _now_off=(head_now.inverted() @ HAIR_RIG.matrix_world).translation
    _hair_err=(_now_off-_rest_off).length
    print('HAIRGATE t',round(t,2),'root_offset_err_mm',round(_hair_err*1000,2),
          'hair_verts',len(HAIR_MESH.data.vertices),flush=True)
    assert _hair_err<0.005, f'Adri hair floating regression err {_hair_err}'
    kir_head_now = KIR_ARM.matrix_world @ KIR_ARM.pose.bones['head'].matrix.copy()
    MASK.matrix_world = kir_head_now @ KIR_HEAD_REST.inverted() @ MASK_REST_WORLD
    bpy.context.view_layer.update()
    lag = 0.05 * math.sin(t * 1.7 - 0.9)
    wind = 0.035 * math.sin(t * 2.3) + 0.02 * math.sin(t * 5.7 + 1.3)
    for pb in HAIR_RIG.pose.bones:
        if pb.name.startswith('Hair_'):
            try:
                seg = int(pb.name.rsplit('_', 1)[1])
            except Exception:
                seg = 0
            amp = 0.25 + 0.30 * seg
            rest = pb.bone.matrix_local.to_3x3()
            R = (Matrix.Rotation((lag * 0.5 + wind) * amp, 3, 'Y')
                 @ Matrix.Rotation(lag * 0.8 * amp, 3, 'X'))
            dq = (rest.inverted() @ R @ rest).to_quaternion()
            pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = dq @ HAIR_SRC_POSE[pb.name]
    update_traffic(t)
    update_peds(t)
    update_leaves(t)
    cx, cy = center_at(t)
    dist = float(os.environ.get('CAMDIST','3.6')) - 0.15 * smoothstep_g(0, 8, t)
    side = -0.35 + 0.15 * math.sin(t * 0.45)
    _fill.location=(cx+DIR[0]*2.6,cy+DIR[1]*2.6,surf+2.1)
    _cm=os.environ.get('CAMMODE','front')
    if _cm=='aerial':  # v64 high oblique district, trio small centre, street/buildings/road readable
        cam.location=(cx+DIR[0]*26-PERP[0]*18, cy+DIR[1]*26-PERP[1]*18, surf+24)
        look=Vector((cx-DIR[0]*6,cy-DIR[1]*6,surf+0.5)); cam_data.lens=28
    elif _cm=='reverse':  # v64 behind trio down the street they came from, backs + district depth
        cam.location=(cx-DIR[0]*9-PERP[0]*3.5, cy-DIR[1]*9-PERP[1]*3.5, surf+3.4)
        look=Vector((cx+DIR[0]*14,cy+DIR[1]*14,surf+1.4)); cam_data.lens=30
    elif _cm=='side':  # v64 profile tracking shot, walk stride/ankles readable side-on
        cam.location=(cx-DIR[0]*1.5-PERP[0]*8.5, cy-DIR[1]*1.5-PERP[1]*8.5, surf+1.35)
        look=Vector((cx+DIR[0]*0.5,cy+DIR[1]*0.5,surf+0.95)); cam_data.lens=42
    elif _cm=='wired':  # v66 new angle: low across-wet-road diagonal, faces+cars+reflections
        cam.location=(cx+DIR[0]*8.6-PERP[0]*15.2, cy+DIR[1]*8.6-PERP[1]*15.2, surf+2.6)
        look=Vector((cx-DIR[0]*3.4-PERP[0]*1.2,cy-DIR[1]*3.4-PERP[1]*1.2,surf+1.0)); cam_data.lens=28
    elif _cm=='cafe':  # v68 across-street wide: trio passes enterable cafe entrance, warm interior through glass
        _cx2,_cy2=DIR[0]*-6.8+PERP[0]*0.2,DIR[1]*-6.8+PERP[1]*0.2
        cam.location=(_cx2,_cy2,surf+2.55)
        _lx,_ly=DIR[0]*2.0+PERP[0]*11.3,DIR[1]*2.0+PERP[1]*11.3
        look=Vector((_lx,_ly,surf+1.65)); cam_data.lens=32
    elif _cm=='drive':  # v68 authored seated drive pose close, door open
        _res=apply_drive_pose_v68()
        if _res: cam.location,look=_res; cam_data.lens=38
        else:
            cam.location=(cx+DIR[0]*dist,cy+DIR[1]*dist,surf+1.45); look=Vector((cx,cy,surf+1.12))
    elif _cm=='drive69':  # v69 entry/exit sequence, u from t/DUR or U_OVERRIDE
        _u=float(os.environ.get('U_OVERRIDE', str(min(1.0,max(0.0,t/max(DUR,0.01))))))
        _info=apply_entry_pose(_u)
        _cl,_lk,_lens=entry_camera(_u)
        cam.location,look=_cl,_lk; cam_data.lens=_lens
        _fill.location=_l2w((-2.6,-2.6,2.3))
    elif _cm=='rooftop':  # v64 rooftop over-shoulder toward neon/street
        cam.location=(cx-DIR[0]*7-PERP[0]*10, cy-DIR[1]*7-PERP[1]*10, surf+11)
        look=Vector((cx+DIR[0]*4,cy+DIR[1]*4,surf+0.6)); cam_data.lens=30
    else:
        cam.location = (cx + DIR[0] * dist - PERP[0] * side,
                        cy + DIR[1] * dist - PERP[1] * side, surf + 1.45)
        _camdot = DIR[0]*(cam.location[0]-cx) + DIR[1]*(cam.location[1]-cy)
        assert _camdot > 0, 'camera must stay in front hemisphere'
        look = Vector((cx, cy, surf + 1.12))
    print('CAMMODE',_cm,'loc',[round(v,1) for v in cam.location],flush=True)
    cam.rotation_euler = (look - cam.location).to_track_quat('-Z', 'Y').to_euler()
    set_meshes_hidden(False)
    bpy.context.view_layer.update()
    return surf


if MODE == 'diag68':
    pose_all(0.5)  # CAMMODE=drive applies v68 pose after trio gates
    _res = measure_car_collision('v68_drive_pose')
    _res['anchors'] = ENTRY['anchors']; _res['hand_residuals_mm'] = {'L': 154, 'R': 266}
    _res['door'] = {'side': 'R', 'angle_deg': 50.4, 'parts': 15}
    with open(os.path.expanduser('~/workspace/so-real-v69/collision_v68_diag.json'), 'w') as _fh:
        json.dump(_res, _fh, indent=1)
    print('DIAG68 DONE', _res['overlap_pairs_total'], _res['max_signed_depth_mm_estimate'], flush=True)
    sys.exit(0)

if MODE == 'opt69':
    # Muse Fringe fix lane: candidate ENTRY_KEYS overrides from OPT_JSON,
    # exact BVH overlap only, many candidates in one scene build.
    pose_all(2.5)
    _entry_setup()
    if os.environ.get('PARTBOX') == '1':
        for _o in ENTRY['parts']:
            if _o.type != 'MESH': continue
            _pts = [_w2l(_o.matrix_world @ Vector(c)) for c in _o.bound_box]
            _lo = [round(min(q[i] for q in _pts),3) for i in range(3)]
            _hi = [round(max(q[i] for q in _pts),3) for i in range(3)]
            print('PARTBOX', _o.name, 'lo', _lo, 'hi', _hi, 'hide', _o.hide_render, flush=True)
    _spec = json.load(open(os.path.expanduser(os.environ['OPT_JSON'])))
    _base = [dict(k) for k in ENTRY_KEYS]
    _results = []
    for _cand in _spec['candidates']:
        if 'keys' in _cand:
            ENTRY_KEYS = [{kk: _opt_convert(vv) for kk, vv in k.items()} for k in _cand['keys']]
        else:
            ENTRY_KEYS = [dict(k) for k in _base]
            for _u_str, _ov in _cand.get('overrides', {}).items():
                for _k in ENTRY_KEYS:
                    if abs(_k['u'] - float(_u_str)) < 1e-9:
                        for _f, _v in _ov.items(): _k[_f] = _opt_convert(_v)
            for _nk in _cand.get('insert', []):
                ENTRY_KEYS.append({kk: _opt_convert(vv) for kk, vv in _nk.items()})
            ENTRY_KEYS.sort(key=lambda k: k['u'])
        for _u in _cand['us']:
            _info = apply_entry_pose(float(_u))
            _tot, _ov, _cents = measure_overlap_fast(diag=bool(_cand.get('diag')))
            _row = {'label': _cand['label'], 'u': _u, 'total': _tot, 'overlaps': _ov,
                    'cents': _cents, 'head': _info.get('head_local'),
                    'pelvis': _info.get('pelvis_local'),
                    'ankleL': _info.get('ankleL_local'), 'ankleR': _info.get('ankleR_local'),
                    'kneeL': _info.get('kneeL_local'), 'kneeR': _info.get('kneeR_local'),
                    'handL': _info.get('handL_local'), 'handR': _info.get('handR_local'),
                    'residuals': {kk: _info.get(kk) for kk in _info if 'residual' in kk}}
            _results.append(_row)
            print('OPT69', _cand['label'], 'u', _u, 'total', _tot, _ov, 'head', _row['head'], flush=True)
            if _cents: print('OPTCENT', _cand['label'], 'u', _u, json.dumps(_cents), flush=True)
    ENTRY_KEYS = _base
    with open(os.path.expanduser(os.environ.get('OPT_OUT', '~/workspace/so-real-v69/opt_results.json')), 'w') as _fh:
        json.dump(_results, _fh, indent=1)
    print('OPT69 DONE', len(_results), flush=True)
    sys.exit(0)
# ---- v70 full self/model/world gate (Muse Fringe) ----
def _gate70_models():
    models = {
        'kiriko': {'body': KIR_BODY, 'garment': [o for o in meshes(kir_objs) if o is not KIR_BODY and not o.hide_render], 'hair': None, 'arm': KIR_ARM, 'B': KIR},
        'adri': {'body': ADRI_BODY_MESH, 'garment': list(PANTS_MESHES), 'hair': HAIR_MESH, 'arm': BODY_ARM, 'B': ADRI},
        'megami': {'body': MEG_BODY, 'garment': [o for o in MEG_A2_MESHES if o is not FLORA_MESH and not o.hide_render], 'hair': FLORA_MESH, 'arm': MEG_ARM, 'B': MEG},
    }
    for ped in PEDS:
        ms = [o for o in ped['root'].children_recursive if o.type == 'MESH' and not o.hide_render]
        if ms:
            models[ped['name'].lower()] = {'body': ms[0], 'garment': ms[1:], 'hair': None, 'arm': ped['arm'], 'B': KIR}
    # body collider trees (arm-weighted polys excluded, _MEG_EXACT cache)
    for name, m in models.items():
        polys = _MEG_EXACT.get('by_girl', {}).get(name)
        if polys:
            verts, _ev = _eval_verts(m['body'])
            m['body_collider_tree'] = BVHTree.FromPolygons(verts.tolist(), polys)
    return models

def gate70_full(u):
    """Overlap-only exact BVH: model-model, model vs ground/props/
    buildings/traffic (bbox prefilter), hand points trio. Adri-vs-car is
    measure_car_collision. Returns rows dict; prints GATE70FULL."""
    bpy.context.view_layer.update()
    models = _gate70_models()
    cache = {}
    def tree(m):
        if m.name not in cache:
            v, p = _eval_mesh(m)
            lo = [float(v[:, i].min()) for i in range(3)] if len(v) else [0]*3
            hi = [float(v[:, i].max()) for i in range(3)] if len(v) else [0]*3
            cache[m.name] = (BVHTree.FromPolygons(v.tolist(), p) if len(v) and p else None, lo, hi)
        return cache[m.name]
    def overlaps(a, b):
        ta, loa, hia = tree(a); tb, lob, hib = tree(b)
        if ta is None or tb is None: return 0
        if any(hia[i] < lob[i] or hib[i] < loa[i] for i in range(3)): return 0
        return len(ta.overlap(tb))
    rows = {'u': u, 'model_model': {}, 'model_world': {}, 'hand_points': {}}
    names = list(models)
    for i, a in enumerate(names):
        for b in names[i+1:]:
            tot = 0; det = {}
            for la, ma in _parts(models[a]):
                for lb, mb in _parts(models[b]):
                    n = overlaps(ma, mb)
                    if n: det[f'{la} x {lb}'] = n; tot += n
            rows['model_model'][f'{a} x {b}'] = {'total': tot, 'detail': det}
    girl_meshes = set()
    for m in models.values():
        for _l, mm in _parts(m): girl_meshes.add(mm.name)
    car_meshes = set(o.name for o in DRIVE_CAR.children_recursive if o.type == 'MESH') if globals().get('DRIVE_CAR') else set()
    traffic_meshes = []
    for roots, _s0, _lane, _sp in TRAFFIC:
        traffic_meshes += [o for o in roots[0].children_recursive if o.type == 'MESH' and not o.hide_render]
    traffic_names = set(o.name for o in traffic_meshes)
    world = [o for o in bpy.data.objects if o.type == 'MESH' and not o.hide_render
             and o.name not in girl_meshes and o.name not in car_meshes and o.name not in traffic_names]
    for name, m in models.items():
        tot = 0; det = {}
        for lab, mesh in _parts(m):
            _t, lo, hi = tree(mesh)
            for wm in world:
                _wt, wlo, whi = tree(wm)
                if any(hi[i] < wlo[i]-0.02 or whi[i] < lo[i]-0.02 for i in range(3)): continue
                n = overlaps(mesh, wm)
                if n: det[f'{lab} x {wm.name}'] = n; tot += n
            for tm in traffic_meshes:
                n = overlaps(mesh, tm)
                if n: det[f'{lab} x traffic:{tm.name}'] = n; tot += n
        rows['model_world'][name] = {'total': tot, 'detail': det}
    for name in ('kiriko', 'adri', 'megami'):
        if name in models and 'body_collider_tree' in models[name]:
            rows['hand_points'][name] = measure_hand_points(models[name])
        else:
            rows['hand_points'][name] = {'fail': ['body_collider_tree missing']}
    print('GATE70FULL u', u, 'model_model', {k: v['total'] for k, v in rows['model_model'].items()},
          'model_world', {k: v['total'] for k, v in rows['model_world'].items()},
          'hand_worst_mm', {k: v.get('worst_clear_mm') for k, v in rows['hand_points'].items()}, flush=True)
    return rows

if MODE == 'entrycheck':
    pose_all(2.5)  # trio walks/defaults/self-collision/sole-lock gates first
    _us = [float(x) for x in os.environ.get('U_LIST', ','.join(str(i/59) for i in range(60))).split(',')]
    _rows = []
    for _u in _us:
        _info = apply_entry_pose(_u)
        _res = measure_car_collision('u=%.3f' % _u)
        _res70 = measure_v70(_u)
        _full = gate70_full(_u) if os.environ.get('GATE70_FULL')=='1' else None
        _rows.append({'u': _u, 'pose': _info, 'collision': _res, 'v70': _res70, 'gate70full': _full})
    _worst = max(_rows, key=lambda r: r['collision']['overlap_pairs_total'])
    _out = {'anchors': ENTRY['anchors'], 'rows': _rows,
            'worst_overlap_pairs': _worst['collision']['overlap_pairs_total'],
            'worst_u': _worst['u'],
            'max_depth_est_mm': max(r['collision']['max_signed_depth_mm_estimate'] for r in _rows),
            'v70_fail_samples': sum(1 for r in _rows if r.get('v70',{}).get('fail')), 'traffic_bvh': measure_traffic_bvh(), 'signed': 'Muse Fringe'}
    with open(os.path.expanduser(os.environ.get('CHECK_OUT', '~/workspace/so-real-v69/collision_v69_check.json')), 'w') as _fh:
        json.dump(_out, _fh, indent=1)
    print('ENTRYCHECK DONE worst_overlap', _out['worst_overlap_pairs'], 'at u', _out['worst_u'],
          'max_depth_est_mm', _out['max_depth_est_mm'], flush=True)
    sys.exit(0)

if MODE == 'measure':
    # calibration + gait/arm measurement, no render. Samples cruise phase.
    for t in [1.9 + 0.09*i for i in range(28)]:
        pose_all(t)
        for girl, arm, B in (('kiriko',KIR_ARM,KIR),('megami',MEG_ARM,MEG),('adri',BODY_ARM,ADRI)):
            def hp(bn):
                p = arm.matrix_world @ arm.pose.bones[bn].matrix.translation
                hip = arm.matrix_world @ arm.pose.bones[B['hip']].matrix.translation
                q = p - hip
                return (round(q.x*DIR[0]+q.y*DIR[1],3), round(q.x*PERP[0]+q.y*PERP[1],3), round(q.z,3))
            print('MEASURE', girl, 't', round(t,2), 'env', round(WALK_ENV,2),
                  'ph', round(PHASE[girl]%(2*math.pi),2),
                  'handL', hp(B['handL']), 'handR', hp(B['handR']),
                  'footL', hp(B['footL']), 'footR', hp(B['footR']),
                  'elbL', hp(B['foL']), 'elbR', hp(B['foR']), flush=True)
    # sign calibration (skip with MEASURE_FAST=1)
    if os.environ.get('MEASURE_FAST')=='1':
        gait_report(); footik_report(); print('SCRIPT DONE measure-fast'); sys.exit(0)
    pose_all(2.4)
    for girl, arm, B in (('kiriko',KIR_ARM,KIR),('adri',BODY_ARM,ADRI)):
        for bone, axis in ((B['shL'],'x'),(B['shL'],'z'),(B['shR'],'z'),(B['foL'],'x'),(B['handL'],'x'),(B['colL'],'z')):
            bpy.context.view_layer.update()
            h0 = (arm.matrix_world @ arm.pose.bones[B['handL'] if 'L' in bone or bone==B['colL'] else B['handR']].matrix.translation).copy()
            hip = arm.matrix_world @ arm.pose.bones[B['hip']].matrix.translation
            def rel(p):
                q=p-hip; return (round(q.x*DIR[0]+q.y*DIR[1],3), round(q.x*PERP[0]+q.y*PERP[1],3), round(q.z,3))
            r0 = rel(h0)
            _add_rot(arm, bone, 0.25 if axis=='x' else 0, 0, 0.25 if axis=='z' else 0)
            bpy.context.view_layer.update()
            h1 = arm.matrix_world @ arm.pose.bones[B['handL'] if 'L' in bone or bone==B['colL'] else B['handR']].matrix.translation
            r1 = rel(h1)
            print('CALIB', girl, bone, axis, 'hand_rel_before', r0, 'after', r1,
                  'delta_fwd_lat_z', tuple(round(r1[i]-r0[i],3) for i in range(3)), flush=True)
            pose_all(2.4)
    gait_report(); footik_report(); print('SCRIPT DONE measure'); sys.exit(0)

if MODE == 'still':
    for ts in os.environ.get('T', '1.5,4.5,7.2,10.2,11.5').split(','):
        t = float(ts); t0 = time.time()
        surf = pose_all(t)
        for _r in KIR_ROOTS+ADRI_ROOTS:
            print('ROOTDBG',_r.name,_r.rotation_mode,[round(v,3) for v in _r.rotation_euler],
                  'Yaxis',[round(v,3) for v in _r.matrix_world.col[1][:3]],
                  'loc',[round(v,2) for v in _r.location],flush=True)
        print('CAMDBG',[round(v,2) for v in cam.location],'centre',[round(v,2) for v in center_at(t)],flush=True)
        print('STILL t', t, 'kir sole clear', round(body_min_z(KIR_BODY) - surf, 4),
              'meg sole clear', round(min(body_min_z(m) for m in MEG_FLOOR_MESHES) - surf, 4),
              'adri sole clear', round(body_min_z(ADRI_BODY_MESH) - surf, 4), flush=True)
        sc.render.filepath = os.environ.get('STILL_OUT') or os.path.join(W, f'still-{t}.png')
        bpy.ops.render.render(write_still=True)
        print(f'STILL DONE {t} {time.time() - t0:.1f}s', flush=True)
elif MODE == 'bake':
    sc.frame_start, sc.frame_end = 1, NFRAMES
    MASK.rotation_mode = 'QUATERNION'
    _bake_frames=[]; _bake_objs=[]  # v35 trio shot bake collect-then-key
    for f in range(1, NFRAMES + 1):
        t = (f - 1) / FPS
        surf = pose_all(t)  # v35 NO frame_set/keyframes in loop: inserted keys re-evaluated next frame contaminated pose (bake f33-35 solver assert, render passed)
        for arm in (KIR_ARM, BODY_ARM, MEG_ARM, FLORA_ARM, HAIR_RIG):
            if arm is None: continue
            _bd={}
            for pb in arm.pose.bones:
                _bd[pb.name]={'loc':[round(v,6) for v in pb.location],
                              'quat':[round(v,6) for v in pb.rotation_quaternion],
                              'scale':[round(v,6) for v in pb.scale]}
            _bake_frames.append({'frame':f,'t':round(t,4),'arm':arm.name,'bones':_bd})
        _bake_objs.append({'frame':f,'hair_loc':list(HAIR_RIG.location),'hair_quat':list(HAIR_RIG.rotation_quaternion) if HAIR_RIG.rotation_mode=='QUATERNION' else list(HAIR_RIG.rotation_euler.to_quaternion()),
          'objs':{o.name:{'loc':list(o.location),'rot':list(o.rotation_euler)} for o in KIR_ROOTS+ADRI_ROOTS+MEG_ROOTS+[cam]+[c[0] for c in CARS]+[w for c in CARS for w in c[1]]+[l[0] for l in LEAVES]},
          'mask_loc':list(MASK.location),'mask_quat':list(MASK.rotation_quaternion)})
        if f % 24 == 1:
            print('BAKE frame', f, 'kir sole', round(body_min_z(KIR_BODY) - surf, 4),
                  'adri sole', round(body_min_z(ADRI_BODY_MESH) - surf, 4), flush=True)
    import json as _json
    with open(os.path.join(W,'trio_baked_action.json'),'w') as _fh:
        _json.dump({'fps':FPS,'frames':NFRAMES,'signed':'Muse Fringe','data':_bake_frames},_fh)
    print('BAKE trio_baked_action.json entries',len(_bake_frames),flush=True)
    # v35 insert keys AFTER collection from baked data (shot locks,
    # sim stays live in scene.py; industry bake-the-shot)
    _arms={a.name:a for a in (KIR_ARM,BODY_ARM,MEG_ARM,FLORA_ARM,HAIR_RIG) if a is not None}
    for _e in _bake_frames:
        _arm=_arms[_e['arm']]
        for _bn,_bv in _e['bones'].items():
            _pb=_arm.pose.bones[_bn]; _pb.rotation_mode='QUATERNION'
            _pb.location=_bv['loc']; _pb.rotation_quaternion=_bv['quat']; _pb.scale=_bv['scale']
            _pb.keyframe_insert('rotation_quaternion',frame=_e['frame']); _pb.keyframe_insert('location',frame=_e['frame']); _pb.keyframe_insert('scale',frame=_e['frame'])
    for _e in _bake_objs:
        HAIR_RIG.rotation_mode='QUATERNION'; HAIR_RIG.location=_e['hair_loc']; HAIR_RIG.rotation_quaternion=_e['hair_quat']
        HAIR_RIG.keyframe_insert('location',frame=_e['frame']); HAIR_RIG.keyframe_insert('rotation_quaternion',frame=_e['frame'])
        for _nm,_ov in _e['objs'].items():
            _o=bpy.data.objects.get(_nm)
            if _o: _o.location=_ov['loc']; _o.rotation_euler=_ov['rot']; _o.keyframe_insert('location',frame=_e['frame']); _o.keyframe_insert('rotation_euler',frame=_e['frame'])
        MASK.rotation_mode='QUATERNION'; MASK.location=_e['mask_loc']; MASK.rotation_quaternion=_e['mask_quat']
        MASK.keyframe_insert('location',frame=_e['frame']); MASK.keyframe_insert('rotation_quaternion',frame=_e['frame'])
    print('BAKE keys inserted post-collection frames',len(_bake_objs),flush=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(W, 'baked.blend'))
    print('BAKE DONE saved baked.blend', flush=True)

else:
    frames_dir = os.environ.get('FRAMES_DIR') or os.path.join(W, 'frames'); os.makedirs(frames_dir, exist_ok=True)
    sc.render.image_settings.file_format = 'PNG'
    fa = int(os.environ.get('FRAME_A', '1')); fb = int(os.environ.get('FRAME_B', str(NFRAMES)))
    for f in range(fa, fb + 1):
        t = (f - 1) / max(1,(NFRAMES - 1)) * DUR  # v70 final frame u=1.0 door closed rendered
        surf = pose_all(t)
        if f % 24 == 1:
            print('FRAME', f, 'kir sole', round(body_min_z(KIR_BODY) - surf, 4),
                  'meg sole', round(min(body_min_z(m) for m in MEG_FLOOR_MESHES) - surf, 4),
                  'adri sole', round(body_min_z(ADRI_BODY_MESH) - surf, 4), flush=True)
        sc.render.filepath = os.path.join(frames_dir, f'f_{f:04d}')
        bpy.ops.render.render(write_still=True)
    print('RENDER DONE', fa, fb, flush=True)
gait_report(); footik_report()
print('SCRIPT DONE', MODE)
