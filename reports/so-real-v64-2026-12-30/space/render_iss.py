#!/usr/bin/env python3
"""So Real v64 lane A SPACE — NASA ISS over Earth still. Muse Fringe.
ISS: real NASA VTAD glTF (ISS_stationary.glb), unmodified geometry/materials.
Backdrop, labelled honestly: Earth = sphere with real NASA Blue Marble
texture (land_shallow_topo, via Wikimedia Commons; eoimages direct gave
empty reply), thin fresnel atmosphere rim shader, black space (no star
texture held, none faked). Sun = Cycles directional light.
"""
import bpy, math, os
from mathutils import Vector

BASE = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

bpy.ops.import_scene.gltf(filepath=os.path.join(BASE, "ISS_stationary.glb"))

# --- Earth backdrop (real NASA Blue Marble texture on a sphere) ---
bpy.ops.mesh.primitive_uv_sphere_add(
    segments=128, ring_count=64, radius=4000.0,
    location=(-900.0, 2600.0, -5600.0))
earth = bpy.context.active_object
earth.name = "Earth_NASA_BlueMarble_backdrop"
earth.rotation_euler = (math.radians(18), 0, math.radians(-115))
mat = bpy.data.materials.new("EarthBlueMarble")
mat.use_nodes = True
nt = mat.node_tree
bsdf = nt.nodes["Principled BSDF"]
tex = nt.nodes.new("ShaderNodeTexImage")
tex.image = bpy.data.images.load(os.path.join(BASE, "earth_blue_marble.jpg"))
nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
bsdf.inputs["Roughness"].default_value = 0.85
earth.data.materials.append(mat)
for p in earth.data.polygons:
    p.use_smooth = True

# Atmosphere rim: slightly larger sphere, fresnel-driven blue emission,
# backface culled by transparent mix. Shader only, labelled as such.
bpy.ops.mesh.primitive_uv_sphere_add(
    segments=96, ring_count=48, radius=4060.0, location=earth.location)
atmo = bpy.context.active_object
atmo.name = "Atmosphere_fresnel_rim_shader"
am = bpy.data.materials.new("AtmosphereRim")
am.use_nodes = True
ant = am.node_tree
ant.nodes.clear()
out = ant.nodes.new("ShaderNodeOutputMaterial")
mix = ant.nodes.new("ShaderNodeMixShader")
transp = ant.nodes.new("ShaderNodeBsdfTransparent")
emit = ant.nodes.new("ShaderNodeEmission")
emit.inputs["Color"].default_value = (0.25, 0.5, 1.0, 1.0)
emit.inputs["Strength"].default_value = 1.6
fres = ant.nodes.new("ShaderNodeFresnel")
fres.inputs["IOR"].default_value = 1.25
ramp = ant.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].position = 0.55
ramp.color_ramp.elements[0].color = (0, 0, 0, 1)
ramp.color_ramp.elements[1].position = 1.0
ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
ant.links.new(fres.outputs["Fac"], ramp.inputs["Fac"])
ant.links.new(ramp.outputs["Color"], mix.inputs["Fac"])
ant.links.new(transp.outputs[0], mix.inputs[1])
ant.links.new(emit.outputs[0], mix.inputs[2])
ant.links.new(mix.outputs[0], out.inputs["Surface"])
atmo.data.materials.append(am)
for p in atmo.data.polygons:
    p.use_smooth = True

# --- Lights: sun + faint blue earthshine from below ---
sun_data = bpy.data.lights.new("Sun", "SUN")
sun_data.energy = 5.0
sun_data.angle = math.radians(0.53)
sun = bpy.data.objects.new("Sun", sun_data)
scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(52), math.radians(18), math.radians(-38))

fill_data = bpy.data.lights.new("Earthshine", "SUN")
fill_data.energy = 0.55
fill_data.color = (0.45, 0.65, 1.0)
fill = bpy.data.objects.new("Earthshine", fill_data)
scene.collection.objects.link(fill)
fill.rotation_euler = (math.radians(-115), 0, math.radians(20))

# --- World: black space, no faked stars ---
world = bpy.data.worlds.new("Space")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.0

# --- Camera framing the 112 m truss ---
cam_data = bpy.data.cameras.new("Cam")
cam_data.lens = 42
cam_data.clip_end = 20000
cam = bpy.data.objects.new("Cam", cam_data)
scene.collection.objects.link(cam)
cam.location = (92.0, -158.0, 62.0)
target = Vector((0.0, 4.0, 4.0))
cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
scene.camera = cam

# --- Render settings: Cycles, 1280x720, OIDN ---
scene.render.engine = "CYCLES"
scene.cycles.samples = 16
scene.cycles.use_denoising = True
scene.cycles.denoiser = "OPENIMAGEDENOISE"
scene.cycles.device = "CPU"
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(BASE, "still-v64-iss-earth.png")
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"

bpy.ops.render.render(write_still=True)
print("RENDER_DONE", scene.render.filepath)
