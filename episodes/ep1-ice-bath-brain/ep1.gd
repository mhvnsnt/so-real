extends SceneTree
var env_data={}; var sched={}
func load_glb(p):
 var d=GLTFDocument.new();var s=GLTFState.new();var e=d.append_from_file(p,s);print("GLB ",p," ",e)
 return d.generate_scene(s) if e==OK else null
func find_all(n,c,o):
 if is_instance_of(n,c):o.append(n)
 for ch in n.get_children():find_all(ch,c,o)
func hide(n,s):
 if n is MeshInstance3D and s in n.name:n.visible=false
 for c in n.get_children():hide(c,s)
func copy_pose(inst):
 var sk=[];find_all(inst,Skeleton3D,sk);if sk.size()<2:return
 var src=sk[0]
 for k in range(1,sk.size()):
  for i in sk[k].get_bone_count():
   var j=src.find_bone(sk[k].get_bone_name(i))
   if j>=0:
    sk[k].set_bone_pose_position(i,src.get_bone_pose_position(j))
    sk[k].set_bone_pose_rotation(i,src.get_bone_pose_rotation(j))
    sk[k].set_bone_pose_scale(i,src.get_bone_pose_scale(j))
func rot_bone(sk,name,axis,ang):
 var i=sk.find_bone(name)
 if i>=0:sk.set_bone_pose_rotation(i,sk.get_bone_pose_rotation(i)*Quaternion(axis,ang))
func box(parent,pos,size,col,alpha=1.0):
 var mi=MeshInstance3D.new();var bm=BoxMesh.new();bm.size=size;mi.mesh=bm;mi.position=pos
 var m=StandardMaterial3D.new();m.albedo_color=Color(col,alpha)
 if alpha<1.0:m.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA
 m.roughness=0.15;mi.material_override=m;parent.add_child(mi);return mi
func _init():_run()
func _run():
 env_data=JSON.parse_string(FileAccess.get_file_as_string("/home/hatch/workspace/so-real-ep1/work/envelopes.json"))
 sched=JSON.parse_string(FileAccess.get_file_as_string("/home/hatch/workspace/so-real-ep1/work/schedule.json"))
 var lines=sched.lines;var total=float(sched.total)
 var phone_t=float(lines[7].start)-2.0;var plug_t=float(lines[12].start)-1.4
 var flood_t=float(lines[14].start)-2.4;var stand_t=float(lines[15].start)-1.0
 var w=Node3D.new();root.add_child(w)
 var we=WorldEnvironment.new();var e=Environment.new()
 e.background_mode=Environment.BG_COLOR;e.background_color=Color(.08,.1,.12)
 e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR;e.ambient_light_color=Color(.75,.8,.88);e.ambient_light_energy=.55
 e.tonemap_mode=Environment.TONE_MAPPER_FILMIC;we.environment=e;w.add_child(we)
 var sun=DirectionalLight3D.new();sun.rotation_degrees=Vector3(-42,-28,0);sun.light_energy=1.05;w.add_child(sun)
 var fill=OmniLight3D.new();fill.position=Vector3(0,2.4,2.2);fill.light_energy=.55;fill.omni_range=6;w.add_child(fill)
 var setn=load_glb("/home/hatch/workspace/3d-show-ep1/locker_room_set.glb")
 if setn:w.add_child(setn)
 var cam=Camera3D.new();cam.fov=42;w.add_child(cam);cam.current=true
 var defs=[
  {"name":"kiriko","x":-0.95,"z":-0.45,"anim":"KirikoIdle","sh":["lShldrBend","rShldrBend"],"fore":["lForearmBend","rForearmBend"],"head":"head","neck":"neckUpper","jaw":"lowerJaw","lids":["lEyelidUpper","rEyelidUpper"]},
  {"name":"adri","x":0.25,"z":0.35,"anim":"AdriIdle","sh":["DEF-upper_arm.L","DEF-upper_arm.R"],"fore":["DEF-forearm.L","DEF-forearm.R"],"head":"head","neck":"neck","jaw":"lowerJaw","lids":["eyelidUpper.L","eyelidUpper.R","lEyelidUpper","rEyelidUpper"]},
  {"name":"megami","x":1.35,"z":0.35,"anim":"","sh":["upper_arm.bend.L","upper_arm.bend.R"],"fore":["forearm.bend.L","forearm.bend.R"],"head":"head","neck":"neck","jaw":"lowerJaw","lids":["eyelidUpper.L","eyelidUpper.R"]}]
 var girls=[]
 for d in defs:
  var inst=Node3D.new();inst.position=Vector3(d.x,0,d.z);w.add_child(inst)
  if d.name=="kiriko":
   var b=load_glb("/home/hatch/workspace/3d-show-casting/fix2/kimiko-fixed.glb");inst.add_child(b);hide(b,"Kiriko Mesh")
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_body_hide.glb"))
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_2k26_thea_fitted.glb"))
   inst.position.y=-0.30
  elif d.name=="adri":
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-ep1/models/Adri-served.glb"))
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-ep1/models/adri-dressed.glb"))
   var dr2=load_glb("/home/hatch/workspace/3d-show-casting/adri-outfits-fix/work/adri-dress-set.glb");inst.add_child(dr2)
   var mis2=[];find_all(dr2,MeshInstance3D,mis2)
   for mi in mis2:
    for si in mi.mesh.get_surface_count():
     var m=mi.mesh.surface_get_material(si)
     if m is BaseMaterial3D:
      var nm=m.duplicate();nm.transparency=BaseMaterial3D.TRANSPARENCY_DISABLED;nm.cull_mode=BaseMaterial3D.CULL_DISABLED;nm.albedo_texture=null;nm.albedo_color=Color(0.75,0.6,0.85,1);mi.set_surface_override_material(si,nm)
  else:
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-ep1/models/megami-test.glb"))
   hide(inst,"Goggles");hide(inst,"AngelHairStraight");inst.scale=Vector3.ONE*1.5
   var st=[inst]
   while not st.is_empty():
    var c=st.pop_back()
    if c.name=="AngelAfro":c.position+=Vector3(-0.05,-0.42,0)
    for ch in c.get_children():st.append(ch)
  var aps=[];find_all(inst,AnimationPlayer,aps)
  var sk=[];find_all(inst,Skeleton3D,sk)
  print(d.name," skels ",sk.size())
  girls.append({"d":d,"inst":inst,"ap":aps[0] if aps.size() else null,"sk":sk,"base_y":inst.position.y,"base_x":d.x})
 await process_frame;await process_frame
 var ag=girls[1];var ask=ag.sk[0];ag["follow"]=[]
 var fmap={"Hair 1":"head","Eyelashes":"head","Necklace":"neck","AdriTop":"chest","Bottom":"hips"}
 var stack=[ag.inst]
 while not stack.is_empty():
  var c=stack.pop_back()
  if fmap.has(c.name):
   var bi=ask.find_bone(fmap[c.name])
   if bi>=0:ag.follow.append({"node":c,"bone":bi,"bind_bone":ask.get_bone_global_pose(bi),"bind_node":c.global_transform})
  for ch in c.get_children():stack.append(ch)
 # tub water, ice, phone, flood, splash
 var water=box(w,Vector3(-0.85,0.82,-0.55),Vector3(1.9,0.05,0.85),Color(0.2,0.6,0.85),0.75)
 var ice=[];var rng=RandomNumberGenerator.new();rng.seed=7
 for i in 30:
  var c=box(w,Vector3(-0.85+rng.randf_range(-0.8,0.8),0.87,-0.55+rng.randf_range(-0.3,0.3)),Vector3.ONE*rng.randf_range(0.05,0.09),Color(0.85,0.95,1.0),0.92)
  c.rotation_degrees=Vector3(rng.randf_range(0,40),rng.randf_range(0,40),0);ice.append(c)
 var ice_base=[];for c in ice:ice_base.append(c.position)
 var flood=box(w,Vector3(-0.4,0.015,0.7),Vector3(0.1,0.02,0.1),Color(0.2,0.55,0.85),0.55);flood.visible=false
 var phone=box(w,Vector3(-0.05,0.95,0.08),Vector3(0.13,0.03,0.26),Color(0.05,0.05,0.08))
 box(phone,Vector3(0,0.012,0),Vector3(0.078,0.004,0.165),Color(0.3,0.7,1.0))
 var splash=CPUParticles3D.new();splash.position=Vector3(-0.6,0.9,0.0);splash.amount=160;splash.lifetime=0.7
 splash.direction=Vector3(0,1,0.7);splash.spread=35;splash.initial_velocity_min=1.2;splash.initial_velocity_max=2.4
 splash.gravity=Vector3(0,-6,0);splash.scale_amount_min=0.012;splash.scale_amount_max=0.03
 splash.color=Color(0.7,0.9,1,0.85);splash.emitting=false;w.add_child(splash)
 var fps=8;var total_f=int(total*fps)
 if OS.get_cmdline_user_args().has("probe"):total_f=1
 for f in total_f:
  var t=float(f)/fps
  var speaker="";var line_i=-1
  for li in lines.size():
   if t>=float(lines[li].start) and t<float(lines[li].start)+float(lines[li].dur):speaker=lines[li].who;line_i=li
  # camera: wide / speaker push / phone close / low flood / end wide
  var cx=0.1;var cz=4.9;var cy=1.4;var tx=0.0;var ty=0.95
  if t>phone_t and t<phone_t+2.0:cx=-0.05;cz=1.5;cy=1.25;tx=-0.02;ty=0.92
  elif t>flood_t-0.3 and t<flood_t+2.6:cx=-0.2;cz=3.6;cy=0.55;tx=-0.4;ty=0.45
  elif speaker=="kiriko":cx=-0.55;cz=3.9;cy=1.3;tx=-0.7;ty=0.95
  elif speaker=="adri":cx=0.25;cz=3.9;cy=1.35;tx=0.25;ty=1.05
  elif speaker=="megami":cx=0.8;cz=3.9;cy=1.35;tx=1.1;ty=1.05
  cam.look_at_from_position(Vector3(cx,cy,cz),Vector3(tx,ty,0.0),Vector3.UP)
  for gi in girls.size():
   var g=girls[gi];var d=g.d
   if g.ap and d.anim!="" and g.ap.has_animation(d.anim):
    var anim=g.ap.get_animation(d.anim)
    if not g.ap.is_playing():g.ap.play(d.anim)
    g.ap.seek(fmod(t,anim.length),true)
   var speaking=(speaker==d.name)
   var env=env_data[d.name];var idx=int(t*30);var v=0.0
   if idx>=0 and idx<env.size():v=float(env[idx])
   var blink=0.0;var bt=fmod(t+gi*1.37,3.1)
   if bt<0.24:blink=sin(bt/0.24*PI)
   g.inst.position.y=g.base_y+sin(t*1.7+gi*2.0)*0.008
   g.inst.rotation_degrees.y=sin(t*0.55+gi*1.8)*5.0+(6.0 if speaking else 0.0)*sin(t*1.3)
   g.inst.rotation_degrees.z=sin(t*0.8+gi)*1.2
   if d.name=="kiriko":
    # sink deeper line5, shift at flood, stand at stand_t
    var sink=smoothstep(float(lines[5].start),float(lines[5].start)+2.0,t)*0.07
    var stand=smoothstep(stand_t,stand_t+1.6,t)
    g.inst.position.y=lerpf(g.base_y-sink+sin(t*1.7)*0.008,0.12,stand)
    g.inst.position.x=g.base_x+smoothstep(flood_t-0.4,flood_t+0.6,t)*0.16
   if d.name=="adri" and t>plug_t and t<plug_t+1.4:
    g.inst.rotation_degrees.x=smoothstep(plug_t,plug_t+0.5,t)*10.0*(1.0-smoothstep(plug_t+0.9,plug_t+1.4,t))
   var sk=g.sk[0]
   var down=0.95 if d.name=="megami" else 0.55
   if d.name=="kiriko" and t<stand_t:down=0.85
   var gest=(0.35*v+0.12*sin(t*3.1+gi)) if speaking else 0.05*sin(t*1.4+gi*2.0)
   rot_bone(sk,d.sh[0],Vector3.FORWARD,down+gest)
   rot_bone(sk,d.sh[1],Vector3.FORWARD,-(down+gest*0.7))
   rot_bone(sk,d.fore[0],Vector3.FORWARD,0.25+gest*0.8)
   rot_bone(sk,d.fore[1],Vector3.FORWARD,-(0.25+gest*0.6))
   var look=0.0
   if not speaking and speaker!="":
    var sx={"kiriko":-0.95,"adri":0.25,"megami":1.35}[speaker]
    look=clampf((sx-d.x)*0.35,-0.4,0.4)
   rot_bone(sk,d.head,Vector3.UP,look+sin(t*0.7+gi)*0.05)
   rot_bone(sk,d.head,Vector3.RIGHT,(0.10*v if speaking else 0.0)+sin(t*1.1+gi)*0.03)
   rot_bone(sk,d.neck,Vector3.UP,look*0.5)
   rot_bone(sk,d.jaw,Vector3.RIGHT,v*0.55)
   for lid in d.lids:rot_bone(sk,lid,Vector3.RIGHT,blink*0.7)
   copy_pose(g.inst)
   if g.has("follow"):
    for fo in g.follow:
     var cur=g.sk[0].get_bone_global_pose(fo.bone)
     fo.node.global_transform=g.inst.global_transform*cur*fo.bind_bone.affine_inverse()*g.inst.global_transform.affine_inverse()*fo.bind_node
   if d.name=="megami":
    var mis=g.get("mis",null)
    if mis==null:
     mis=[]
     var all=[];find_all(g.inst,MeshInstance3D,all)
     for m2 in all:
      if m2.mesh and m2.mesh.get_blend_shape_count()>0:mis.append(m2)
     g["mis"]=mis;print("MOUTH MESHES ",mis.size())
    for mi in mis:
     if mi.mesh:
      for i in mi.mesh.get_blend_shape_count():
       if "Mouth Open" in mi.mesh.get_blend_shape_name(i):mi.set_blend_shape_value(i,v*0.9)
  # physics beats
  var shift=smoothstep(flood_t-0.4,flood_t+0.6,t)*0.14
  var slosh=0.012+(0.05*exp(-absf(t-flood_t-0.6)) if t>flood_t-0.4 else 0.0)
  water.position.y=0.82+sin(t*2.4)*slosh-smoothstep(flood_t,flood_t+3.0,t)*0.12
  water.rotation_degrees.z=sin(t*1.9)*slosh*55.0
  for i in ice.size():
   var c=ice[i];var b=ice_base[i]
   c.position=Vector3(b.x+shift*0.6+sin(t*1.7+i)*0.012,water.position.y+0.05+sin(t*2.6+i*1.37)*0.018,b.z+cos(t*1.4+i)*0.01)
   c.rotation_degrees.y+=0.4;c.rotation_degrees.x=sin(t*2.0+i)*14.0
  var creep=smoothstep(phone_t,phone_t+1.8,t)*0.16+smoothstep(flood_t,flood_t+1.0,t)*0.05
  var buzzing=(t>phone_t and t<phone_t+2.0) or (t>flood_t and t<flood_t+0.8)
  phone.position=Vector3(-0.05+creep+(sin(t*70.0)*0.006 if buzzing else 0.0),0.95,0.08+creep*0.5)
  phone.rotation_degrees.y=creep*160.0
  if t>flood_t:
   flood.visible=true;splash.emitting=t<flood_t+1.6
   var gg=smoothstep(flood_t,flood_t+4.0,t)
   flood.scale=Vector3(lerpf(1.0,48.0,gg),1,lerpf(1.0,28.0,gg))
  await process_frame
  root.get_texture().get_image().save_jpg("/home/hatch/workspace/so-real-ep1/frames/f%04d.jpg"%f,0.88)
  if f%60==0:print("FRAME ",f,"/",total_f)
 print("DONE");quit()
