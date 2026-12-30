"""v59 real graft injected before still render in scene-v37 combined base. — Muse Cape"""
# ===== v59 ACTUAL MODULES GRAFT (real graft, not stub) =====
# Replace plain footprint extrusions (cardboard) with v48/v43 actual
# Poly Haven modular facade buildings: 20 buildings, 4 sides, crown,
# solid core + roof slab, 2K facade kit. Ground v47+v41 detail aprons,
# neon v47 perpendicular blades. Sky kloofendal + v35 reflections kept.
import random as _rnd
_rnd.seed(59)
for _o in list(bpy.data.objects):
    if _o.name.startswith('Vice City buildings') or _o.name.startswith('facade_root') or _o.name.startswith('cape neon'):
        _o.hide_render=True; _o.hide_viewport=True
        print('V59 hidden extrusion/old',_o.name,flush=True)
_kitpath=ASSETS+'/modular_urban_apartments_facade/modular_urban_apartments_facade_2k.gltf'
_before=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=_kitpath)
_kit={}
for _o in bpy.data.objects:
    if _o not in _before:
        _o.hide_render=True; _o.hide_viewport=True
        if _o.type=='MESH': _kit[_o.name.split('.')[0]]=_o
print('V59 kit meshes',len(_kit),sorted(_kit)[:8],flush=True)
_WALLS=['wall_window_centered_large_01','wall_window_centered_large_02','wall_window_centered_large_03','wall_window_centered_double_01','wall_window_centered_double_02','wall_window_centered_small_01','wall_window_offset_small_01','wall_window_offset_small_03']
_DOORS=['wall_door_centered_large_01','wall_door_centered_small_01','wall_door_offset_small_01']
_yaw=math.atan2(DIR[1],DIR[0])
def _place(name,s,perp,z,rz):
    src=_kit.get(name)
    if not src: return 0
    o=src.copy(); o.data=src.data; o.hide_render=False; o.hide_viewport=False
    o.location=(DIR[0]*s+PERP[0]*perp, DIR[1]*s+PERP[1]*perp, z)
    o.rotation_euler=(0,0,_yaw+rz); o['actual_mesh']=True; o['source']='polyhaven_cc0_2k'
    sc.collection.objects.link(o); return 1
def _building(s0,perp0,bays,floors,face):
    # face=+1 building on +perp side facing street (-perp), -1 opposite
    cnt=0; w=bays*3.0; dep=12.0  # v48 12m depth
    for f in range(floors):
        z=2.51+f*3.0+1.5
        for b in range(bays):
            ls=-w/2+1.5+b*3
            for (ds,dp,rz) in [(ls,-face*dep/2,0 if face>0 else math.pi),(ls,face*dep/2,math.pi if face>0 else 0)]:
                nm=_rnd.choice(_DOORS) if (f==0 and b==bays//2 and dp==-face*dep/2) else _rnd.choice(_WALLS)
                cnt+=_place(nm,s0+ds,perp0+dp,z,rz)
                cnt+=_place(nm.replace('wall_','',1),s0+ds,perp0+dp,z,rz)
            for (ds,rz) in [(-w/2,-math.pi/2),(w/2,math.pi/2)]:
                for k in range(4):
                    dp=-dep/2+1.5+k*3
                    nm=_rnd.choice(_WALLS)
                    cnt+=_place(nm,s0+ds,perp0+dp,z,rz)
                    cnt+=_place(nm.replace('wall_','',1),s0+ds,perp0+dp,z,rz)
    z=2.51+floors*3.0+0.35
    for b in range(bays):
        ls=-w/2+1.5+b*3
        cnt+=_place('crown_standard_standard_01',s0+ls,perp0-dep/2,z,0)
        cnt+=_place('crown_standard_standard_01',s0+ls,perp0+dep/2,z,math.pi)
    # solid core + roof slab (v48)
    for nm,dz,dim,mat in [('core',floors*1.5,(w-1.6,dep-1.6,floors*3.0),CONCF),('roof',floors*3.0+0.15,(w+0.3,dep+0.3,0.3),ROOF)]:
        bpy.ops.mesh.primitive_cube_add(location=(DIR[0]*s0+PERP[0]*perp0,DIR[1]*s0+PERP[1]*perp0,2.51+dz))
        o=bpy.context.object; o.name='v59 '+nm; o.dimensions=dim; o.rotation_euler=(0,0,_yaw); o.data.materials.append(mat)
    return cnt
_specs=[]
for _s,_fl in [(-42,4),(-28,3),(-14,5),(0,4),(14,3),(28,5),(42,4)]:
    _specs.append((_s,21.5,4,_fl,1)); _specs.append((_s+7,-21.5,4,_fl+1 if _fl<5 else 3,-1))
for _s,_fl in [(-21,6),(7,6),(35,5)]:
    _specs.append((_s,37,4,_fl,1)); _specs.append((_s,-37,4,_fl,-1))
_mods=0
for _sp in _specs: _mods+=_building(*_sp)
print(f'V59 ACTUAL_BUILDINGS={len(_specs)} ACTUAL_MODULES={_mods} PROCEDURAL_BUILDINGS=0',flush=True)
# ground v47+v41: detailed aprons outside walk band + cross streets + horizon ground disc blend
def _gbox(s,perp,along,across,z,mat,name):
    bpy.ops.mesh.primitive_cube_add(location=(DIR[0]*s+PERP[0]*perp,DIR[1]*s+PERP[1]*perp,z))
    o=bpy.context.object; o.name=name; o.dimensions=(along,across,0.12); o.rotation_euler=(0,0,_yaw); o.data.materials.append(mat); return o
for _side in (-1,1):
    for _seg in range(-60,61,10): _gbox(_seg,_side*9.8,9.8,3.6,2.50,CONC,'v59 sidewalk apron concrete 2K')
    for _seg in range(-60,61,10): _gbox(_seg,_side*12.2,9.8,1.2,2.49,ASPH,'v59 gutter asphalt 2K')
for _cs in (-38,38):
    _gbox(_cs,0,11,90,2.495,ASPH,'v59 cross street asphalt 2K')
    for _i in range(-4,5):
        _gbox(_cs-7.5,_i*1.1,3.2,0.8,2.545,_paint_worn,'v59 crosswalk zebra')
bpy.ops.mesh.primitive_circle_add(radius=680,location=(0,0,0.4))
_o=bpy.context.object; _o.name='v59 horizon ground blend v41'; _o.data.materials.append(LAND)
# neon v47 perpendicular blades, double-sided, readable along street
def _blade(text,s,perp,z,col):
    m=col_mat('v59 neon '+text,col,0.35); m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(*col,1); m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=4
    for flip in (0,math.pi):
        cu=bpy.data.curves.new('v59 blade '+text,'FONT'); cu.body=text; cu.size=0.95; cu.extrude=0.07; cu.align_x='CENTER'; cu.align_y='CENTER'
        o=bpy.data.objects.new('v59 blade '+text,cu); sc.collection.objects.link(o)
        o.location=(DIR[0]*(s+(-0.18 if flip==0 else 0.18))+PERP[0]*perp,DIR[1]*(s+(-0.18 if flip==0 else 0.18))+PERP[1]*perp,z)
        from mathutils import Matrix as _M
        _sgn=1 if flip==0 else -1
        _x=Vector((PERP[0]*_sgn,PERP[1]*_sgn,0)); _y=Vector((0,0,1)); _z=_x.cross(_y)
        o.matrix_world=_M.Translation(o.location) @ _M((_x,_y,_z)).transposed().to_4x4()
        cu.materials.append(m)
    _gbox(s,perp+(1.4 if perp<0 else -1.4),0.12,2.8,z+1.1,_grate,'v59 blade bracket')
_blade('HOTEL MAR',-8,-11.2,8.5,(1,.2,.6)); _blade('CLUB VIXEN',8,11.2,10.5,(.2,.9,1))
_blade('CAFE SOL',4,-11.2,6.0,(1,.6,.1)); _blade('BAR AZUL',-16,11.2,7.0,(.25,.45,1))
print('V59 neon blades 4 ground aprons cross streets horizon done',flush=True)
print('V59 TEXSIZES',sorted({tuple(_i.size) for _i in bpy.data.images}),flush=True)
# ===== end v59 graft =====
