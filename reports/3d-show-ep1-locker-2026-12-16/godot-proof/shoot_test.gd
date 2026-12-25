extends SceneTree
const OUT="/home/hatch/workspace/3d-show-ep1"
func load_glb(p):
 var doc=GLTFDocument.new(); var st=GLTFState.new()
 var err=doc.append_from_file(p,st); print("GLB ",p," err=",err)
 return doc.generate_scene(st) if err==OK else null
func find_all(n,cls,out):
 if is_instance_of(n,cls): out.append(n)
 for c in n.get_children(): find_all(c,cls,out)
func aabb(n):
 var box=AABB(); var first=true; var mis=[]; find_all(n,MeshInstance3D,mis)
 for mi in mis:
  if not mi.visible: continue
  var b=mi.global_transform*mi.get_aabb()
  if b.size.y>0.05 and b.size.y<2.5 and b.size.x<2.0:
   box=b if first else box.merge(b); first=false
 return box
func hide_named(n,s):
 if n is MeshInstance3D and s in n.name: n.visible=false; print("HIDE ",n.name)
 for c in n.get_children(): hide_named(c,s)
func box(parent,pos,size,col,alpha=1.0):
 var mi=MeshInstance3D.new(); var bm=BoxMesh.new(); bm.size=size; mi.mesh=bm; mi.position=pos
 var m=StandardMaterial3D.new(); m.albedo_color=Color(col,alpha)
 if alpha<1.0: m.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA
 m.roughness=0.2; mi.material_override=m; parent.add_child(mi); return mi
func _init(): _run()
func _run():
 DirAccess.make_dir_recursive_absolute(OUT+"/test-frames")
 var world=Node3D.new(); root.add_child(world)
 var we=WorldEnvironment.new(); var e=Environment.new()
 e.background_mode=Environment.BG_COLOR; e.background_color=Color(0.08,0.12,0.14)
 e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color=Color(0.7,0.75,0.8); e.ambient_light_energy=0.55
 e.tonemap_mode=Environment.TONE_MAPPER_FILMIC
 we.environment=e; world.add_child(we)
 var sun=DirectionalLight3D.new(); sun.rotation_degrees=Vector3(-50,-25,0); sun.light_energy=1.1; world.add_child(sun)
 var fill=DirectionalLight3D.new(); fill.rotation_degrees=Vector3(-15,150,0); fill.light_energy=0.35; world.add_child(fill)
 var setn=load_glb(OUT+"/locker_room_set.glb")
 if setn: world.add_child(setn)
 var cam=Camera3D.new(); cam.fov=42; world.add_child(cam); cam.current=true
 # Kiriko IMPULSE at tub, Adri GROUNDED centre, Megami PROPHET right
 var defs=[
  {"name":"kiriko","glb":"/home/hatch/workspace/3d-show-casting/fix2/kimiko-fixed.glb","x":-1.25,"z":-0.15,"anim":"KirikoIdle","overlay":"/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_2k26_thea_fitted.glb","bodyhide":"/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_body_hide.glb","hide":"Kiriko Mesh","yfix":-0.9},
  {"name":"adri","glb":OUT+"/models/Adri-served.glb","x":0.05,"z":0.35,"anim":"AdriIdle"},
  {"name":"megami","glb":OUT+"/models/megami-test.glb","x":1.3,"z":0.35,"anim":"","scale":1.5},
 ]
 var girls=[]
 for d in defs:
  var inst=Node3D.new(); inst.position=Vector3(d.x,0,d.z); world.add_child(inst)
  var body=load_glb(d.glb); inst.add_child(body)
  if d.has("hide"): hide_named(body,d.hide)
  if d.has("bodyhide"): inst.add_child(load_glb(d.bodyhide))
  if d.has("overlay"): inst.add_child(load_glb(d.overlay))
  if d.name=="adri":
   var dr=load_glb(OUT+"/models/adri-dressed.glb"); inst.add_child(dr)
   if FileAccess.file_exists(OUT+"/models/adri-dress.glb"):
    inst.add_child(load_glb(OUT+"/models/adri-dress.glb")); print("ADRI DRESS overlay")
  if d.name=="megami":
   hide_named(inst,"Full"); hide_named(inst,"Hair.001")
   var stack=[inst]
   while not stack.is_empty():
    var c=stack.pop_back()
    if c.name=="afro_Parvati": c.position+=Vector3(0,-0.42,0); print("AFRO moved")
    for ch in c.get_children(): stack.append(ch)
  if d.has("scale"): inst.scale=Vector3.ONE*d.scale
  await process_frame; await process_frame
  var bx=aabb(inst); print("AABB ",d.name," ",bx)
  inst.position.y-=bx.position.y
  if d.has("yfix"): inst.position.y+=d.yfix
  await process_frame; bx=aabb(inst)
  print("GROUNDED ",d.name," miny=",bx.position.y," h=",bx.size.y)
  inst.position.x+=d.x-bx.get_center().x
  var aps=[]; find_all(inst,AnimationPlayer,aps)
  var ap=aps[0] if aps.size()>0 else null
  if ap: print("ANIMS ",d.name," ",ap.get_animation_list())
  girls.append({"d":d,"inst":inst,"ap":ap,"base_y":inst.position.y,"base_x":inst.position.x})
 # tub water (tub centre -0.7,-0.55 in godot coords from set), ice, phone, flood
 var water=box(world,Vector3(-0.85,0.82,-0.55),Vector3(1.9,0.05,0.85),Color(0.2,0.6,0.85),0.75)
 var ice=[]; var rng=RandomNumberGenerator.new(); rng.seed=7
 for i in 30:
  var c=box(world,Vector3(-0.85+rng.randf_range(-0.8,0.8),0.87,-0.55+rng.randf_range(-0.3,0.3)),Vector3.ONE*rng.randf_range(0.05,0.09),Color(0.85,0.95,1.0),0.92)
  c.rotation_degrees=Vector3(rng.randf_range(0,40),rng.randf_range(0,40),0); ice.append(c)
 var ice_base=[]; for c in ice: ice_base.append(c.position)
 var flood=box(world,Vector3(-0.4,0.015,0.7),Vector3(0.1,0.02,0.1),Color(0.2,0.55,0.85),0.55)
 flood.visible=false
 var phone=box(world,Vector3(-0.05,0.95,0.08),Vector3(0.13,0.03,0.26),Color(0.05,0.05,0.08))
 box(phone,Vector3(0,0.012,0),Vector3(0.078,0.004,0.165),Color(0.3,0.7,1.0))
 var splash=CPUParticles3D.new(); splash.position=Vector3(-0.6,0.9,0.0); splash.amount=160; splash.lifetime=0.7
 splash.direction=Vector3(0,1,0.7); splash.spread=35; splash.initial_velocity_min=1.2; splash.initial_velocity_max=2.4
 splash.gravity=Vector3(0,-6,0); splash.scale_amount_min=0.012; splash.scale_amount_max=0.03
 splash.color=Color(0.7,0.9,1,0.85); splash.emitting=false; world.add_child(splash)
 cam.position=Vector3(0,1.4,5.0); cam.look_at(Vector3(0,1.0,0),Vector3.UP)
 await process_frame; await process_frame; await process_frame
 root.get_texture().get_image().save_png(OUT+"/probe-test.png"); print("PROBE saved")
 if OS.get_cmdline_user_args().has("probe"): quit(); return
 var fps=15
 for f in 15*fps:
  var t=float(f)/fps
  for gi in girls.size():
   var g=girls[gi]; var d=g.d
   if g.ap and d.anim!="" and g.ap.has_animation(d.anim):
    if not g.ap.is_playing(): g.ap.play(d.anim)
    g.ap.advance(1.0/fps)
   var amp=0.012 if d.name=="megami" else 0.004
   g.inst.position.y=g.base_y+sin(t*1.6+gi*2.1)*amp
   g.inst.rotation_degrees.y=sin(t*0.5+gi*1.7)*4.0
  # Kiriko shift 8.6s -> slosh
  var k=girls[0].inst
  var shift=smoothstep(8.6,9.4,t)*0.14
  k.position.x=girls[0].base_x+shift
  k.rotation_degrees.z=sin(clampf((t-8.6)*2.2,0,3.0))*2.5 if t>8.6 else 0.0
  var slosh=0.012+(0.05*exp(-absf(t-9.6)) if t>8.6 else 0.0)
  water.position.y=0.82+sin(t*2.4)*slosh; water.rotation_degrees.z=sin(t*1.9)*slosh*55.0
  for i in ice.size():
   var c=ice[i]; var b=ice_base[i]
   c.position=Vector3(b.x+shift*0.6+sin(t*1.7+i)*0.012,0.87+sin(t*2.6+i*1.37)*0.018+slosh*0.6,b.z+cos(t*1.4+i)*0.01)
   c.rotation_degrees.y+=0.4; c.rotation_degrees.x=sin(t*2.0+i)*14.0
  # phone buzz creep 4-8s
  var creep=smoothstep(4.0,8.0,t)*0.16
  phone.position=Vector3(-0.05+creep+(sin(t*70.0)*0.006 if t>4.0 and t<8.2 else 0.0),0.95,0.08+creep*0.5)
  phone.rotation_degrees.y=creep*160.0
  # flood 10s+
  if t>10.0:
   flood.visible=true; splash.emitting=t<11.6
   var gg=smoothstep(10.0,14.2,t)
   flood.scale=Vector3(lerpf(1.0,48.0,gg),1,lerpf(1.0,28.0,gg))
   water.position.y-=gg*0.1
  var push=clampf(t/15.0,0,1)
  cam.position=Vector3(lerpf(0.2,0.0,push),lerpf(1.45,1.2,push),lerpf(5.2,4.6,push))
  cam.look_at(Vector3(-0.1,0.95,-0.1),Vector3.UP)
  await process_frame; await process_frame
  root.get_texture().get_image().save_jpg(OUT+"/test-frames/f%04d.jpg"%f,0.88)
  if f%45==0: print("FRAME ",f)
 print("DONE"); quit()
