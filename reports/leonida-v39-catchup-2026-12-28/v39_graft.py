"""v39 next-block + horizon graft — additive, call build(origin,heading_deg) in Fringe scene. Real PBR materials expected from scene tex_mat; signs extruded neon text (v32 method). No hand-tool cars/peds."""
import bpy,json,math,os
def build(plan_path=None,ground_z=2.53):
    plan=json.load(open(plan_path or os.path.join(os.path.dirname(__file__),"v39_plan.json")))
    made=0
    for b in plan["next_blocks"]:
        bpy.ops.mesh.primitive_cube_add(location=(b["s"],b["perp"],ground_z+b["h"]/2))
        o=bpy.context.object; o.name=b["id"]; o.dimensions=(b["w"],b["d"],b["h"]); made+=1
        cu=bpy.data.curves.new("neon "+b["sign"],"FONT"); cu.body=b["sign"]; cu.size=0.6; cu.extrude=0.05; cu.bevel_depth=0.012; cu.align_x="CENTER"
        so=bpy.data.objects.new("v39 neon "+b["id"],cu); bpy.context.collection.objects.link(so)
        so.location=(b["s"],b["perp"]-(9 if b["perp"]>0 else -9),ground_z+4.5); made+=1
    for h in plan["horizon"]:
        a=math.radians(h["angle_deg"])
        bpy.ops.mesh.primitive_cube_add(location=(math.cos(a)*h["radius"],math.sin(a)*h["radius"],ground_z+h["h"]/2))
        o=bpy.context.object; o.name=h["id"]; o.dimensions=(30,30,h["h"]); made+=1
    print("V39 GRAFT objects",made); return made
# — Muse Cape (v39 lane)
