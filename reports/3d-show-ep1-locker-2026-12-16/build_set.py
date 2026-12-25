import bpy, math, os
from mathutils import Vector
OUT="/home/hatch/workspace/3d-show-ep1"
bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(name,color,rough=0.6,metal=0.0,emit=None):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*color,1)
    b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    if emit: b.inputs["Emission Color"].default_value=(*emit,1); b.inputs["Emission Strength"].default_value=2.0
    return m
def tilemat(name,c1,c2,scale=8):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    b=nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=0.25
    tc=nt.nodes.new("ShaderNodeTexCoord"); mp=nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(scale,scale,scale)
    ck=nt.nodes.new("ShaderNodeTexChecker"); ck.inputs["Color1"].default_value=(*c1,1); ck.inputs["Color2"].default_value=(*c2,1); ck.inputs["Scale"].default_value=1
    nt.links.new(tc.outputs["Generated"],mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"],ck.inputs["Vector"])
    nt.links.new(ck.outputs["Color"],b.inputs["Base Color"]); return m
FLOOR=tilemat("floor_tile",(0.75,0.82,0.85),(0.35,0.55,0.6),10)
WALL=tilemat("wall_teal_tile",(0.15,0.45,0.48),(0.2,0.55,0.55),14)
WHITE=mat("tub_white",(0.92,0.95,0.96),0.2); STEEL=mat("steel",(0.6,0.65,0.7),0.3,0.9)
LOCKER=mat("locker_blue",(0.1,0.25,0.55),0.4,0.3); WOOD=mat("bench_wood",(0.55,0.35,0.18),0.8)
TOWEL=mat("towel_white",(0.95,0.93,0.88),1.0); TOWEL2=mat("towel_teal",(0.1,0.6,0.6),1.0)
BAG=mat("gear_bag_red",(0.65,0.1,0.12),0.8); BAG2=mat("gear_bag_black",(0.08,0.08,0.1),0.8)
PHONE=mat("phone_black",(0.02,0.02,0.03),0.3); SCREEN=mat("phone_screen",(0.2,0.6,1),0.2,0,(0.2,0.6,1))
MIRROR=mat("mirror",(0.85,0.92,0.95),0.05,1.0); DARK=mat("drain_dark",(0.1,0.1,0.12),0.5,0.6)
def box(name,loc,scale,material,bevel=0.0,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bevel>0:
        mod=o.modifiers.new("bev","BEVEL"); mod.width=bevel; mod.segments=3
        bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier=mod.name)
    if material: o.data.materials.append(material)
    return o
def cyl(name,loc,radius,depth,material,rot=(0,0,0),verts=32):
    bpy.ops.mesh.primitive_cylinder_add(radius=radius,depth=depth,location=loc,rotation=rot,vertices=verts)
    o=bpy.context.object; o.name=name
    if material: o.data.materials.append(material)
    return o
# Room: floor, back + side walls (open front for camera)
box("floor",(0,0,-0.05),(8,6,0.1),FLOOR)
box("back_wall",(0,2.6,1.6),(8,0.15,3.2),WALL)
box("left_wall",(-3.6,0,1.6),(0.15,5.4,3.2),WALL)
box("right_wall",(3.6,0,1.6),(0.15,5.4,3.2),WALL)
box("wall_stripe",(0,2.51,2.35),(8,0.04,0.28),mat("stripe_gold",(0.9,0.65,0.1),0.5))
# Lockers along back-left
for i in range(5):
    x=-3.0+i*0.62
    box(f"locker_{i}",(x,2.28,1.0),(0.56,0.45,2.0),LOCKER,0.02)
    box(f"locker_vent_{i}",(x,2.04,1.72),(0.36,0.03,0.22),DARK)
    box(f"locker_handle_{i}",(x+0.18,2.03,1.05),(0.04,0.04,0.22),STEEL)
# Bench right
box("bench_top",(2.35,1.9,0.48),(2.0,0.45,0.09),WOOD,0.02)
for dx in (-0.85,0.85): box("bench_leg",(2.35+dx,1.9,0.22),(0.09,0.4,0.45),STEEL)
# Towels on bench + hook rail
box("towel_bench",(1.85,1.9,0.58),(0.55,0.38,0.1),TOWEL,0.04)
box("towel_bench2",(2.75,1.9,0.58),(0.5,0.36,0.1),TOWEL2,0.04)
cyl("towel_rail",(2.4,2.45,1.65),0.025,1.8,STEEL,(0,math.radians(90),0))
box("towel_hanging",(2.0,2.42,1.25),(0.5,0.05,0.8),TOWEL,0.03)
box("towel_hanging2",(2.8,2.42,1.3),(0.45,0.05,0.7),TOWEL2,0.03)
# Gear bags floor
for i,(x,y,m) in enumerate([(2.5,0.9,BAG),(3.05,0.35,BAG2),(-2.7,0.7,BAG2)]):
    b=box(f"gear_bag_{i}",(x,y,0.24),(0.75,0.42,0.48),m,0.14)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.2,minor_radius=0.025,location=(x,y,0.52),rotation=(0,0,0))
    t=bpy.context.object; t.name=f"bag_strap_{i}"; t.scale=(1.4,0.7,0.6); t.data.materials.append(DARK)
# Ice tub centre-left: outer shell, rim, inner cavity visual (water added in Godot)
box("tub_outer",(-0.7,0.55,0.42),(2.3,1.15,0.84),WHITE,0.16)
box("tub_inner_dark",(-0.7,0.55,0.78),(2.02,0.9,0.16),mat("tub_inner",(0.55,0.75,0.82),0.2),0.08)
for sx in (-1,1):
    cyl("tub_foot",(-0.7+sx*0.9,0.55,0.05),0.07,0.1,STEEL)
# Faucet + shower heads back wall
cyl("faucet_pipe",(-0.7,2.42,1.5),0.035,0.9,STEEL)
cyl("faucet_spout",(-0.7,2.18,1.92),0.03,0.5,STEEL,(math.radians(90),0,0))
for x in (1.4,2.2):
    cyl("shower_pipe",(x,2.45,2.0),0.03,1.1,STEEL)
    cyl("shower_head",(x,2.28,2.52),0.11,0.07,STEEL,(math.radians(25),0,0))
# Mirror + sign board
box("mirror",(0.9,2.5,1.75),(1.3,0.05,1.1),MIRROR,0.02)
box("sign_board",(-0.7,2.5,2.72),(2.2,0.05,0.42),mat("sign_navy",(0.05,0.1,0.3),0.5))
bpy.ops.object.text_add(location=(-0.7,2.46,2.72),rotation=(math.radians(90),0,0))
txt=bpy.context.object; txt.name="sign_text"; txt.data.body="ICE BATH  •  RECOVERY"; txt.data.size=0.19; txt.data.align_x='CENTER'; txt.data.align_y='CENTER'
txt.data.materials.append(mat("sign_white",(1,1,1),0.5,0,(1,1,1)))
# Floor drain
cyl("floor_drain",(0.9,-0.7,0.015),0.17,0.03,STEEL)
for a in range(8):
    cyl("drain_hole",(0.9+0.09*math.cos(a*math.pi/4),-0.7+0.09*math.sin(a*math.pi/4),0.032),0.022,0.012,DARK)
# Phone prop on tub edge (animated in Godot separately too)
box("phone_prop",(-0.05,0.08,0.9),(0.09,0.18,0.018),PHONE,0.01,(0,0,0.4))
box("phone_screen_prop",(-0.05,0.08,0.912),(0.078,0.165,0.004),SCREEN,0.005,(0,0,0.4))
# Timer prop on bench
cyl("timer_prop",(1.45,1.75,0.6),0.09,0.05,mat("timer_yellow",(0.95,0.75,0.1),0.5),(math.radians(90),0,0))
# ---- Grease Pencil storyboard / blocking layer ----
gp_data=bpy.data.grease_pencils.new("Storyboard_GP")
gp=bpy.data.objects.new("Storyboard_GreasePencil",gp_data); bpy.context.collection.objects.link(gp)
layer=gp_data.layers.new("blocking",set_active=True)
frame=layer.frames.new(1)
# GP v3 API: drawing strokes
try:
    drawing=frame.drawing
    def stroke(points,radius=0.02):
        drawing.add_strokes([len(points)])
        s=drawing.strokes[-1]
        for i,p in enumerate(points):
            s.points[i].position=p; s.points[i].radius=radius
        s.cyclic=False
    # tub outline, phone arrow, flood arrows, camera cone (in plan, z=2.9 overhead board)
    stroke([(-1.85,0.0,2.9),(0.45,0.0,2.9),(0.45,1.1,2.9),(-1.85,1.1,2.9),(-1.85,0.0,2.9)])
    stroke([(-0.05,0.08,2.9),(0.35,-0.45,2.9),(0.8,-0.65,2.9)])  # phone creep -> drain
    for x in (-1.4,-0.7,0.0):
        stroke([(x,-0.05,2.9),(x+0.15,-0.8,2.9),(x+0.3,-1.5,2.9)])  # flood spread
    stroke([(0,-3.4,2.9),(-2.2,0.4,2.9)]); stroke([(0,-3.4,2.9),(2.2,0.4,2.9)])  # camera cone
    print("GP strokes ok",len(drawing.strokes))
except Exception as e:
    print("GP API fallback:",e)
# Camera + light for storyboard render
bpy.ops.object.camera_add(location=(0,-6.2,2.6),rotation=(math.radians(72),0,0))
cam=bpy.context.object; bpy.context.scene.camera=cam; cam.data.lens=32
bpy.ops.object.light_add(type='AREA',location=(0,-2,4)); bpy.context.object.data.energy=900; bpy.context.object.data.size=5
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=960; sc.render.resolution_y=720
sc.render.filepath=os.path.join(OUT,"set_storyboard_blender.png")
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"locker_room_set.blend"))
# Export meshes (not GP/camera/light) to GLB for Godot
for o in bpy.context.scene.objects: o.select_set(o.type in ('MESH','FONT'))
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"locker_room_set.glb"),export_format='GLB',use_selection=True,export_apply=True)
print("SET DONE")
