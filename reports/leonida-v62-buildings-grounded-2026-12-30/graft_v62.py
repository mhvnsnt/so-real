"""v62 building fix graft — Muse Cape
Root causes fixed vs v59-v61:
1. Kit module origin is corner-bottom (x -3..0, z 0..3, front -Y), v59
   placed it as if centre-origin: every module shifted 1.5m along wall
   and 1.5m up = floating cutouts, corner gaps, seams.
2. hide_render on facade_root empties did not hide their children: old
   facade spans rendered through the new buildings.
3. Core inset 0.8m behind zero-thickness wall plane: see-through gaps
   around window boxes (black cutouts). Core now 0.26m behind plane.
4. Buildings fronted 4m behind sidewalk apron over bare ground.
   Front face now meets a continuous sidewalk apron + stone plinth.
5. Crown/base/dado/cornice only front/back or missing. Now all 4 sides
   + corner piers every floor.
6. Neon blade basis used PERP as text-right: mirrored. Text-right now
   Z x normal, normal along +/-DIR, readable both directions.
"""
import random as _rnd
_rnd.seed(62)
def _hide_tree(o):
    o.hide_render=True; o.hide_viewport=True
    for c in o.children: _hide_tree(c)
_hidden=0
for _o in list(bpy.data.objects):
    if _o.name.startswith(('Vice City buildings','facade_root','cape neon','factory_root')):
        _hide_tree(_o); _hidden+=1
print('V62 hidden old extrusion/facade trees',_hidden,flush=True)
_kitpath=ASSETS+'/modular_urban_apartments_facade/modular_urban_apartments_facade_2k.gltf'
_before=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=_kitpath)
_kit={}
for _o in bpy.data.objects:
    if _o not in _before:
        _o.hide_render=True; _o.hide_viewport=True
        if _o.type=='MESH': _kit[_o.name.split('.')[0]]=_o
print('V62 kit meshes',len(_kit),flush=True)
_WALLS=['wall_window_centered_large_01','wall_window_centered_large_02','wall_window_centered_large_03','wall_window_centered_double_01','wall_window_centered_double_02','wall_window_centered_small_01','wall_window_offset_small_01','wall_window_offset_small_03']
_DOORS=['wall_door_centered_large_01','wall_door_centered_small_01','wall_door_offset_small_01']
_GZ=2.51  # drawn street surface
_D=Vector((DIR[0],DIR[1],0)); _P=Vector((PERP[0],PERP[1],0)); _Z=Vector((0,0,1))
_yaw=math.atan2(DIR[1],DIR[0])
def _w(s,perp,z): return _D*s+_P*perp+Vector((0,0,z))
def _place(name,center,outward,z_bottom):
    """center: Vector xy target for module bbox centre; outward: unit Vector
    the facade front (-Y local) must face; z_bottom: bbox bottom height."""
    src=_kit.get(name)
    if not src: return 0
    bb=[Vector(c) for c in src.bound_box]
    mn=Vector((min(c[i] for c in bb) for i in range(3)))
    mx=Vector((max(c[i] for c in bb) for i in range(3)))
    c=Vector(((mn.x+mx.x)/2,(mn.y+mx.y)/2,mn.z))
    X=_Z.cross(outward).normalized(); Y=-outward
    R=Matrix((X,Y,_Z)).transposed()
    o=src.copy(); o.data=src.data; o.hide_render=False; o.hide_viewport=False
    o.parent=None
    target=Vector((center.x,center.y,z_bottom))
    o.matrix_world=Matrix.Translation(target-R@c) @ R.to_4x4()
    o['actual_mesh']=True; o['source']='polyhaven_cc0_2k'
    sc.collection.objects.link(o); return 1
def _box(s,perp,zc,along,across,h,mat,name):
    bpy.ops.mesh.primitive_cube_add(location=_w(s,perp,zc))
    o=bpy.context.object; o.name=name; o.dimensions=(along,across,h)
    o.rotation_euler=(0,0,_yaw)
    if mat: o.data.materials.append(mat)
    return o
def _building(s0,perp0,bays,floors,face):
    cnt=0; w=bays*3.0; dep=12.0
    # four walls: (outward, list of (s,perp) bay centres)
    walls=[]
    for sgn in (-1,1):  # front/back, outward -/+ PERP
        walls.append((_P*sgn,[(s0-w/2+1.5+b*3,perp0+sgn*dep/2) for b in range(bays)],sgn==-face))
    for sgn in (-1,1):  # sides, outward -/+ DIR
        walls.append((_D*sgn,[(s0+sgn*w/2,perp0-dep/2+1.5+k*3) for k in range(4)],False))
    for outward,baylist,is_front in walls:
        for (bs,bp) in baylist:
            ctr=_w(bs,bp,0)
            cnt+=_place('base_standard_01',ctr,outward,_GZ)
            cnt+=_place('dado_standard_standard_01',ctr,outward,_GZ+0.75)
            for f in range(floors):
                zb=_GZ+f*3.0
                nm=_rnd.choice(_DOORS) if (f==0 and is_front and bs==baylist[len(baylist)//2][0]) else _rnd.choice(_WALLS)
                cnt+=_place(nm,ctr,outward,zb)
                cnt+=_place(nm.replace('wall_','',1),ctr,outward,zb)
                if f<floors-1:
                    cnt+=_place('cornice_standard_standard_01',ctr,outward,zb+2.8)
            cnt+=_place('cornice_standard_standard_01',ctr,outward,_GZ+floors*3.0)
            cnt+=_place('crown_standard_standard_01',ctr,outward,_GZ+floors*3.0+0.2)
    # corner piers every floor + crown piers
    for ds in (-w/2,w/2):
        for dp in (-dep/2,dep/2):
            out=(_D*(1 if ds>0 else -1)+_P*(1 if dp>0 else -1)).normalized()
            ctr=_w(s0+ds,perp0+dp,0)
            for f in range(floors):
                cnt+=_place('wall_pier_standard_01',ctr,out,_GZ+f*3.0)
            cnt+=_place('crown_pier_pedestal_01',ctr,out,_GZ+floors*3.0+0.2)
    # solid core 0.26m behind facade planes + roof slab with overhang
    _box(s0,perp0,_GZ+floors*1.5,w-0.52,dep-0.52,floors*3.0,CONCF,'v62 core')
    _box(s0,perp0,_GZ+floors*3.0+0.1,w+0.5,dep+0.5,0.2,ROOF,'v62 roof slab')
    # stone plinth sunk into ground, top proud of sidewalk: grounded base
    _box(s0,perp0,_GZ+0.02,w+0.7,dep+0.7,0.55,CONC,'v62 plinth')
    return cnt
_specs=[]
for _s,_fl in [(-42,4),(-28,3),(-14,5),(0,4),(14,3),(28,5),(42,4)]:
    _specs.append((_s,18.6,4,_fl,1)); _specs.append((_s+7,-18.6,4,_fl+1 if _fl<5 else 3,-1))
for _s,_fl in [(-56,5),(-70,6),(-84,5),(-98,6),(56,4),(70,6)]:
    _specs.append((_s,18.6,4,_fl,1)); _specs.append((_s+7,-18.6,4,_fl,-1))
for _s,_fl in [(-21,6),(7,6),(35,5)]:
    _specs.append((_s,36.6,4,_fl,1)); _specs.append((_s,-36.6,4,_fl,-1))
_mods=sum(_building(*_sp) for _sp in _specs)
print(f'V62 ACTUAL_BUILDINGS={len(_specs)} ACTUAL_MODULES={_mods} PROCEDURAL_BUILDINGS=0 FRONT_FACE_PERP=12.6',flush=True)
# continuous sidewalk apron curb->building front + gutter + cross streets
def _gbox(s,perp,along,across,z,mat,name):
    o=_box(s,perp,z,along,across,0.12,mat,name)
    if o.data.uv_layers:
        for _l in o.data.uv_layers.active.data:
            _l.uv=(_l.uv[0]*along/4.0,_l.uv[1]*across/4.0)
    return o
for _side in (-1,1):
    for _seg in range(-110,111,10):
        _gbox(_seg,_side*10.1,9.9,5.0,2.50,CONC,'v62 sidewalk apron to building front')
    for _seg in range(-60,61,10):
        _gbox(_seg,_side*7.35,9.9,0.5,2.47,ASPH,'v62 gutter')
for _cs in (-38,38):
    _gbox(_cs,0,11,90,2.495,ASPH,'v62 cross street')
    for _i in range(-4,5):
        _gbox(_cs-7.5,_i*1.1,3.2,0.8,2.545,_paint_worn,'v62 crosswalk zebra')
# horizon: large grounded disc at street level, no floating edge
bpy.ops.mesh.primitive_circle_add(radius=680,location=(0,0,2.42))
_o=bpy.context.object; _o.name='v62 horizon ground'; _o.data.materials.append(CONC)
if _o.data.uv_layers:
    for _l in _o.data.uv_layers.active.data: _l.uv=(_l.uv[0]*300,_l.uv[1]*300)
# neon blades: face normal along +/-DIR, readable approaching either way
def _blade(text,s,perp,z,col):
    m=col_mat('v62 neon '+text,col,0.35)
    bs=m.node_tree.nodes['Principled BSDF']
    bs.inputs['Emission Color'].default_value=(*col,1); bs.inputs['Emission Strength'].default_value=4
    for sgn in (1,-1):
        cu=bpy.data.curves.new('v62 blade '+text,'FONT'); cu.body=text; cu.size=0.72
        cu.extrude=0.07; cu.align_x='CENTER'; cu.align_y='CENTER'
        o=bpy.data.objects.new('v62 blade '+text,cu); sc.collection.objects.link(o)
        N=_D*sgn; X=_Z.cross(N).normalized()  # det+1 readable near face; backing panel occludes far copy
        loc=_w(s,perp,z)+N*0.10
        o.matrix_world=Matrix.Translation(loc) @ Matrix((X,_Z,N)).transposed().to_4x4()
        cu.materials.append(m)
        print('V62 blade',text,'sgn',sgn,'loc',[round(v,1) for v in loc],'Xcol',[round(v,2) for v in o.matrix_world.col[0][:3]],'Zcol',[round(v,2) for v in o.matrix_world.col[2][:3]],flush=True)
    _pw=len(text)*0.46
    bpy.ops.mesh.primitive_cube_add(location=_w(s,perp,z))
    _po=bpy.context.object; _po.name='v62 blade backing '+text
    _po.dimensions=(_pw,0.07,1.05); _po.rotation_euler=(0,0,_yaw+math.pi/2)
    _po.data.materials.append(_grate)
    _gbox(s,perp+(1.0 if perp<0 else -1.0),0.12,2.2,z+1.1,_grate,'v62 blade bracket')
_blade('HOTEL MAR',-8,-11.4,8.5,(1,.2,.6)); _blade('CLUB VIXEN',8,11.4,10.5,(.2,.9,1))
_blade('CAFE SOL',4,-11.4,6.0,(1,.6,.1)); _blade('BAR AZUL',-16,11.4,7.0,(.25,.45,1))
print('V62 neon blades 4 readable basis, aprons, horizon done',flush=True)
print('V62 TEXSIZES',sorted({tuple(_i.size) for _i in bpy.data.images}),flush=True)
# ===== end v62 graft =====
