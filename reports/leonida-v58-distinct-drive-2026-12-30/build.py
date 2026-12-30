import bpy, math, os, random
OUT=os.path.expanduser("~/workspace/so-real/reports/leonida-v58-distinct-drive-2026-12-30/frames")
CAR=os.path.expanduser("~/workspace/so-real/work-v50/work/CarConcept.glb")
CHAR=os.path.expanduser("~/workspace/so-real/work-v50/work/megami-dec.glb")
def mat(n,c,rough=.8,emit=None,es=0):
 m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
 b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough
 if emit: b.inputs['Emission Color'].default_value=(*emit,1);b.inputs['Emission Strength'].default_value=es
 return m
def box(n,loc,scale,m,rot=0):
 bpy.ops.mesh.primitive_cube_add(location=loc);o=bpy.context.object;o.name=n;o.dimensions=scale;o.rotation_euler[2]=rot
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if m:o.data.materials.append(m)
 return o
def cyl(n,loc,r,h,m,verts=12):
 bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=h,location=loc);o=bpy.context.object;o.name=n
 if m:o.data.materials.append(m)
 return o
def cone(n,loc,r,h,m):
 bpy.ops.mesh.primitive_cone_add(vertices=16,radius1=r,radius2=0,depth=h,location=loc);o=bpy.context.object;o.name=n
 if m:o.data.materials.append(m)
 return o
def sph(n,loc,r,m,sz=1):
 bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc);o=bpy.context.object;o.name=n;o.scale[2]=sz
 if m:o.data.materials.append(m)
 return o
def text(t,loc,size,m,rot=(math.radians(90),0,0)):
 bpy.ops.object.text_add(location=loc,rotation=rot);o=bpy.context.object;o.data.body=t;o.data.size=size;o.data.align_x='CENTER'
 o.data.extrude=.08
 if m:o.data.materials.append(m)
 return o
def tree(x,y,kind,leaf,trunk):
 cyl("trunk",(x,y,2),.18,4,trunk)
 if kind=='palm':
  for a in range(7):
   ang=a/7*math.tau; box("frond",(x+math.cos(ang)*1.6,y+math.sin(ang)*1.6,4.6),(3.2,.35,.08),leaf,ang)
 elif kind=='oak':
  sph("canopy",(x,y,5),2.6,leaf,.65);sph("canopy",(x+1.6,y+.6,4.4),1.8,leaf,.6);sph("canopy",(x-1.6,y-.4,4.5),1.7,leaf,.6)
 else: cone("pine",(x,y,4.5),1.7,5,leaf)
def building(x,y,w,d,h,m,win,seed):
 box("bldg",(x,y,h/2),(w,d,h),m)  # solid depth, side/back/roof via cube
 box("roof",(x,y,h+.15),(w+.3,d+.3,.3),mat("roofm",(.15,.15,.17)))
 rnd=random.Random(seed)
 for fx in range(int(w//1.6)):
  for fz in range(int(h//2.2)):
   if rnd.random()<.75:
    box("win",(x-w/2+.9+fx*1.6,y-d/2-.06,1.4+fz*2.2),(.9,.12,1.3),win)
STOPS=[
 ("VICE CITY / LEONIDA","HOTEL MAR",(1,.35,.75),(.95,.75,.65),'palm','neon'),
 ("ORLANDO / AMBROSIA","AMBROSIA",(.2,.8,1),(.8,.85,.9),'palm','lake'),
 ("JACKSONVILLE","JAX RIVER",(.3,.9,.6),(.65,.7,.75),'oak','river'),
 ("SAVANNAH","SAVANNAH",(.5,1,.5),(.75,.65,.55),'oak','oaks'),
 ("WASHINGTON DC","CAPITAL CITY",(.9,.9,1),(.92,.92,.9),'oak','dc'),
 ("BALTIMORE","BALTIMORE HARBOR",(.2,.7,1),(.6,.45,.4),'pine','harbor'),
 ("PHILADELPHIA","PHILLY", (1,.6,.2),(.55,.5,.5),'pine','philly'),
 ("LIBERTY CITY","LIBERTY CITY",(.6,.8,1),(.35,.4,.5),'pine','liberty'),
]
for idx,(city,sign,neon,wallc,tk,kind) in enumerate(STOPS):
 bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
 sc.render.engine='CYCLES';sc.cycles.samples=8;sc.cycles.use_denoising=True
 sc.render.resolution_x=960;sc.render.resolution_y=540
 w=bpy.data.worlds.new("W");sc.world=w;w.use_nodes=True
 bg=w.node_tree.nodes['Background']
 skies=[(.35,.6,.95),(.5,.75,1),(.55,.7,.9),(.65,.8,.85),(.6,.75,.95),(.45,.6,.8),(.55,.65,.85),(.25,.35,.6)]
 bg.inputs[0].default_value=(*skies[idx],1);bg.inputs[1].default_value=0.55
 sun=bpy.data.objects.new("sun",bpy.data.lights.new("sun",'SUN'));sc.collection.objects.link(sun)
 sun.rotation_euler=(math.radians(50+idx*3),0,math.radians(30+idx*12));sun.data.energy=2.6
 road=mat("road",(.12,.12,.13),.95);grass=mat("grass",(.18,.45,.2));sand=mat("sand",(.85,.75,.55))
 water=mat("water",(.05,.3,.55),.15);leaf=mat("leaf",(.1,.45,.15));trunk=mat("trunk",(.35,.22,.12))
 wall=mat("wall",wallc,.85);wall2=mat("wall2",tuple(max(0,c-.18) for c in wallc),.85)
 win=mat("win",(.9,.85,.5),.3,(1,.85,.45),.7);neonm=mat("neon",neon,.4,neon,3.5)
 white=mat("white",(.95,.95,.93),.7);brick=mat("brick",(.55,.25,.18),.9);steel=mat("steel",(.5,.55,.6),.4)
 box("ground",(0,25,-.1),(140,110,.2),sand if kind=='neon' else grass)
 box("road",(0,0,.02),(9,110,.08),road)  # road along Y, car nose along Y
 for y in range(-40,50,6): box("lane",(0,y,.08),(.25,2.5,.03),mat("lane",(1,.85,.3)))
 box("walkL",(-6,0,.06),(3,110,.12),mat("conc",(.6,.6,.58)))
 box("walkR",(6,0,.06),(3,110,.12),mat("conc2",(.6,.6,.58)))
 rnd=random.Random(idx*99)
 heights={'neon':(10,20),'lake':(6,12),'river':(12,26),'oaks':(5,9),'dc':(7,11),'harbor':(8,18),'philly':(12,28),'liberty':(20,45)}[kind]
 for side in(-1,1):
  y=-16
  while y<42:
   bw=rnd.uniform(7,11);bd=rnd.uniform(8,13);bh=rnd.uniform(*heights)
   building(side*rnd.uniform(19,24),y,bw,bd,bh,wall if rnd.random()<.6 else (brick if kind in('harbor','philly','oaks') else wall2),win,idx*100+int(y)+side)
   y+=bd+2.5
 for i in range(9):
  tree(-8.5,-30+i*9,tk,leaf,trunk);tree(8.5,-26+i*9,tk,leaf,trunk)
 # distinct landmark
 if kind=='neon':
  box("hotel",(-15,18,9),(12,10,18),mat("pink",(.95,.6,.7)));text("HOTEL MAR",(-15,12.8,15),1.6,neonm)
  box("club",(15,10,5),(11,9,10),mat("teal",(.1,.5,.55)));text("CLUB VIXEN",(15,5.3,8),1.3,mat("n2",(.2,1,1),.4,(.2,1,1),3.5))
  box("ocean",(0,62,.05),(140,30,.1),water)
 elif kind=='lake':
  cyl("lake",(22,30,.05),13,.1,water,32);cone("spire",(-16,24,12),3,16,white);sph("globe",(-16,24,21),3.2,steel)
  text(sign,(-14,12,10),1.4,neonm)
 elif kind=='river':
  box("river",(0,48,.05),(140,22,.1),water)
  for x in(-18,18): box("pylon",(x,48,9),(1.5,1.5,18),steel)
  box("bridge",(0,48,15),(80,3,1),steel);text(sign,(14,14,12),1.4,neonm)
 elif kind=='oaks':
  for i in range(5): tree(-4+i*2,28+i*3,'oak',leaf,trunk)
  box("church",(16,26,6),(9,9,12),white);cone("steeple",(16,26,17),2.5,10,white);text(sign,(-14,14,8),1.4,neonm)
 elif kind=='dc':
  cyl("domebase",(0,42,5),7,10,white,24);sph("dome",(0,42,11),6,white,.8);cyl("spire",(0,42,17),.5,4,white)
  cone("obelisk",(-20,34,14),2.2,28,white);text(sign,(15,14,9),1.3,neonm)
 elif kind=='harbor':
  box("harbor",(24,20,.05),(34,70,.1),water)
  for i in range(3):
   box("crane",(12,5+i*16,9),(.6,.6,18),mat("crane",(1,.5,.1)));box("arm",(18,5+i*16,17.5),(13,.6,.6),mat("crane2",(1,.5,.1)))
  text(sign,(-14,14,10),1.2,neonm)
 elif kind=='philly':
  box("tower",(0,44,17),(10,10,34),steel);cone("spire",(0,44,40),3,12,steel)
  box("hall",(-18,30,7),(12,10,14),brick);cyl("clock",(-18,30,17),2,6,white);text(sign,(14,14,10),1.5,neonm)
 elif kind=='liberty':
  box("bay",(0,64,.05),(140,26,.1),water)
  cyl("statuebase",(-24,50,4),3,8,mat("stone",(.6,.6,.55)))
  cyl("statue",(-24,50,13),1.4,10,mat("patina",(.3,.65,.55)));cone("crown",(-24,50,19.5),1.4,3,mat("patina2",(.3,.65,.55)))
  box("arm",(-22.5,50,16),(.5,.5,5),mat("patina3",(.3,.65,.55)))
  text(sign,(14,16,14),1.5,neonm)
 # hero car along road (nose +Y) + character beside it
 try:
  before=set(bpy.context.scene.objects)
  bpy.ops.import_scene.gltf(filepath=CAR)
  cars=[o for o in bpy.context.scene.objects if o not in before and o.parent is None]
  for o in cars: o.location=(1.8,-14,0.45);o.rotation_euler[2]+=3.14159
 except Exception as e: print("car",e)
 # moving camera: different angle/height each stop
 cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam"));sc.collection.objects.link(cam);sc.camera=cam
 cam.location=([-6,6,-7,5,-6,7,-5,6][idx],-38,8+idx)
 cam.rotation_euler=(math.radians(78),0,math.radians([-8,8,-10,6,-8,10,-6,8][idx]))
 cam.data.lens=32
 # city label sign foreground
 sc.render.filepath=f"{OUT}/{idx:02d}.png"
 bpy.ops.render.render(write_still=True)
 print("STOP",idx,city,flush=True)
print("DONE")
