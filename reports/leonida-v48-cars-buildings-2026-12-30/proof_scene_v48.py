import bpy,os,math,sys,mathutils
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from v43_actual_buildings import build
bpy.ops.wm.read_factory_settings(use_empty=True)
build()
TEX=os.path.expanduser('~/workspace/so-real/work-v24/assets/tex2')
def pbr(name,base,repeat):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree
    b=nt.nodes['Principled BSDF']
    tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value=(repeat,repeat,repeat)
    nt.links.new(tc.outputs['UV'],mp.inputs['Vector'])
    def img(suffix,cs='sRGB'):
        t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{TEX}/{base}_{suffix}.jpg')
        t.image.colorspace_settings.name=cs;nt.links.new(mp.outputs['Vector'],t.inputs['Vector']);return t
    nt.links.new(img('Diffuse').outputs['Color'],b.inputs['Base Color'])
    nt.links.new(img('Rough','Non-Color').outputs['Color'],b.inputs['Roughness'])
    nm=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(img('nor_gl','Non-Color').outputs['Color'],nm.inputs['Color'])
    nt.links.new(nm.outputs['Normal'],b.inputs['Normal']);return m
def mat(n,c,rough=.9,emit=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough
    if emit:b.inputs['Emission Color'].default_value=(*emit,1);b.inputs['Emission Strength'].default_value=4
    return m
def box(n,loc,scale,m):
    bpy.ops.mesh.primitive_cube_add(location=loc);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(m);return o
def plane(n,loc,scale,m):
    bpy.ops.mesh.primitive_plane_add(location=loc);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(m);return o
asphalt=pbr('asphalt_pbr','asphalt_02',24);concrete=pbr('concrete_pbr','concrete_pavement_02',18)
plane('ground',(0,0,-.05),(110,70,1),pbr('grass','leafy_grass',30))
plane('road',(0,0,0),(110,5.5,1),asphalt)
plane('cross_road',(38,0,.005),(5.5,70,1),asphalt)  # cross street east
plane('cross_road_w',(-38,0,.005),(5.5,70,1),asphalt)
for side in(-1,1):  # raised sidewalks + curbs both sides, full length
    box('sidewalk',(0,side*7.6,.09),(110,2.1,.09),concrete)
    box('curb',(0,side*5.65,.07),(110,.18,.14),mat('curb',(0.55,0.55,0.52)))
    box('sidewalk_cross',(38+side*7.6,0,.09),(2.1,70,.09),concrete)
for x in range(-100,101,6):plane('lane',(x,0,.02),(1.4,.12,1),mat('paint_y',(0.9,0.75,0.25)))
for cx in(38,-38):  # crosswalks zebra
    for i in range(-4,5):plane('crosswalk',(cx-7.5,i*1.1,.02),(1.6,.4,1),mat('paint_w',(0.92,0.92,0.9)))
    for i in range(-4,5):plane('crosswalk',(cx,i*1.1+ (8 if i>=0 else -8),.02),(.4,1.6,1),mat('paint_w2',(0.92,0.92,0.9)))
for x in range(-90,91,15):  # street lamps
    for side in(-1,1):
        bpy.ops.mesh.primitive_cylinder_add(radius=.07,depth=5.5,location=(x,side*6.4,2.75))
        o=bpy.context.object;o.data.materials.append(mat('pole',(0.15,0.16,0.18),.4))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.22,location=(x,side*6.4,5.6))
        o=bpy.context.object;o.data.materials.append(mat('lamp',(1,.9,.6),.3,(1,.85,.5)))
car=os.path.expanduser('~/workspace/so-real/work-v33/assets/CarConcept.glb')
if os.path.exists(car):
    # cars ALONG road (road runs X): driving lanes + parked at curbs, nose with traffic
    # car length is local Y; road runs X, so rz=+-90 puts nose along lane.
    # Rotate via empty parent: rotating glTF root alone is cancelled by child parent-inverse.
    for loc,rz in[((2,-2.5,0),90),((-24,2.5,0),-90),((-14,-4.3,0),90),((18,4.3,0),-90),((30,-4.3,0),90)]:
        before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=car)
        e=bpy.data.objects.new('car_root',None);bpy.context.collection.objects.link(e)
        for o in list(bpy.data.objects):
            if o not in before and o is not e and o.parent is None:
                o.parent=e;o.matrix_parent_inverse=mathutils.Matrix.Identity(4)
        e.location=loc;e.rotation_euler=(0,0,math.radians(rz))
# PERPENDICULAR blade signs: face along street (+-X), readable driving/walking, double-sided + bracket
def blade(text,x,y,z,color):
    for flip in(0,math.pi):
        bpy.ops.object.text_add(location=(x+(0.16 if flip==0 else -0.16),y,z),rotation=(math.radians(90),0,math.radians(90)+flip))
        o=bpy.context.object;o.name='blade_'+text;o.data.body=text;o.data.size=0.82;o.data.align_x='CENTER';o.data.extrude=.07
        o.data.materials.append(mat(text+str(flip),color,.35,color))
    box('bracket',(x,y+(1.2 if y<0 else -1.2),z+.9),(.06,1.4,.06),mat('bracket',(0.1,0.1,0.12),.4))
    box('blade_back',(x,y,z),(.08,len(text)*.34,.95),mat('back_'+text,(0.05,0.05,0.09),.5))
blade('HOTEL MAR',-8,-8.6,7.5,(1,.2,.6));blade('CLUB VIXEN',8,8.6,10,(.2,.9,1))
blade('CAFE SOL',4,-8.6,5.5,(1,.6,.1));blade('BAR AZUL',-16,8.6,6.5,(.25,.45,1))
tree=os.path.expanduser('~/workspace/so-real/work-v24/assets/tree/island_tree_01_2k.gltf')
if os.path.exists(tree):
    for x in(-30,-15,15,30):
        for side in(-1,):
            before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=tree)
            for o in bpy.data.objects:
                if o not in before and o is not e and o.parent is None:o.location=(x,side*8.6,0)
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'));bpy.context.collection.objects.link(sun)
sun.rotation_euler=(math.radians(55),0,math.radians(35));sun.data.energy=4
w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True
w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.55,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=4;sc.cycles.use_denoising=True
sc.render.resolution_x=960;sc.render.resolution_y=540
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));bpy.context.collection.objects.link(cam);sc.camera=cam;cam.data.lens=26
shots=[((-48,-1,3.2),(30,0,7),'proof-a-street.png'),((-30,-26,20),(20,10,5),'proof-b-oblique.png'),((52,1,3.2),(-30,0,8),'proof-c-reverse.png')]
out=os.path.dirname(os.path.abspath(__file__))
for loc,tgt,name in shots:
    cam.location=loc;d=[t-l for t,l in zip(tgt,loc)]
    cam.rotation_euler=mathutils.Vector(d).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=os.path.join(out,name);bpy.ops.render.render(write_still=True);print('RENDERED',name)
