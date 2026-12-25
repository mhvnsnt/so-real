extends SceneTree
var env_data={}
func load_glb(p):
 var d=GLTFDocument.new();var s=GLTFState.new();var e=d.append_from_file(p,s);print("GLB ",p," ",e)
 return d.generate_scene(s) if e==OK else null
func find_all(n,c,o):
 if is_instance_of(n,c):o.append(n)
 for ch in n.get_children():find_all(ch,c,o)
func hide(n,s):
 if n is MeshInstance3D and s in n.name:n.visible=false;print("HIDE ",n.name)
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
 if i>=0:
  var q=sk.get_bone_pose_rotation(i)
  sk.set_bone_pose_rotation(i,q*Quaternion(axis,ang))
func _init():_run()
func _run():
 env_data=JSON.parse_string(FileAccess.get_file_as_string("/home/hatch/workspace/3d-show-alive/work/envelopes.json"))
 var w=Node3D.new();root.add_child(w)
 var we=WorldEnvironment.new();var e=Environment.new()
 e.background_mode=Environment.BG_COLOR;e.background_color=Color(.08,.1,.12)
 e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR;e.ambient_light_color=Color(.75,.8,.88);e.ambient_light_energy=.55
 e.tonemap_mode=Environment.TONE_MAPPER_FILMIC
 we.environment=e;w.add_child(we)
 var sun=DirectionalLight3D.new();sun.rotation_degrees=Vector3(-42,-28,0);sun.light_energy=1.05;sun.shadow_enabled=false;w.add_child(sun)
 var fill=OmniLight3D.new();fill.position=Vector3(0,2.4,2.2);fill.light_energy=.55;fill.omni_range=6;w.add_child(fill)
 var setn=load_glb("/home/hatch/workspace/3d-show-ep1/locker_room_set.glb")
 if setn:w.add_child(setn)
 var cam=Camera3D.new();cam.fov=40;w.add_child(cam);cam.current=true
 var defs=[
  {"name":"kiriko","x":-1.05,"anim":"KirikoIdle","start":1.0,"sh":["lShldrBend","rShldrBend"],"fore":["lForearmBend","rForearmBend"],"head":"head","neck":"neckUpper","jaw":"lowerJaw","lids":["lEyelidUpper","rEyelidUpper"]},
  {"name":"adri","x":0.0,"anim":"AdriIdle","start":3.6,"sh":["DEF-upper_arm.L","DEF-upper_arm.R"],"fore":["DEF-forearm.L","DEF-forearm.R"],"head":"head","neck":"neck","jaw":"lowerJaw","lids":["eyelidUpper.L","eyelidUpper.R","lEyelidUpper","rEyelidUpper"]},
  {"name":"megami","x":1.05,"anim":"","start":6.4,"sh":["upper_arm.bend.L","upper_arm.bend.R"],"fore":["forearm.bend.L","forearm.bend.R"],"head":"head","neck":"neck","jaw":"lowerJaw","lids":["eyelidUpper.L","eyelidUpper.R"]}]
 var girls=[]
 for d in defs:
  var inst=Node3D.new();inst.position=Vector3(d.x,0,0.35);w.add_child(inst)
  if d.name=="kiriko":
   var b=load_glb("/home/hatch/workspace/3d-show-casting/fix2/kimiko-fixed.glb");inst.add_child(b);hide(b,"Kiriko Mesh")
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_body_hide.glb"))
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_2k26_thea_fitted.glb"))
  elif d.name=="adri":
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-ep1/models/Adri-served.glb"))
   var dr=load_glb("/home/hatch/workspace/3d-show-ep1/models/adri-dressed.glb");inst.add_child(dr)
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
  print(d.name,"anims ",aps[0].get_animation_list() if aps.size() else []," skels ",sk.size())
  girls.append({"d":d,"inst":inst,"ap":aps[0] if aps.size() else null,"sk":sk})
 await process_frame;await process_frame
 # Adri overlay bone-follow setup
 var ag=girls[1];var ask=ag.sk[0];ag["follow"]=[]
 var fmap={"Hair 1":"head","Eyelashes":"head","Necklace":"neck","AdriTop":"chest","Bottom":"hips"}
 var stack=[ag.inst]
 while not stack.is_empty():
  var c=stack.pop_back()
  if fmap.has(c.name):
   var bi=ask.find_bone(fmap[c.name])
   ag.follow.append({"node":c,"bone":bi,"bind_bone":ask.get_bone_global_pose(bi),"bind_node":c.global_transform})
   print("FOLLOW ",c.name," -> ",fmap[c.name]," ",bi)
  for ch in c.get_children():stack.append(ch)
 var fps=12;var total=int(OS.get_cmdline_user_args()[0])*fps if OS.get_cmdline_user_args().size()>0 else 11*fps
 DirAccess.make_dir_recursive_absolute("/home/hatch/alive2work/frames")
 for f in total:
  var t=float(f)/fps
  # camera: wide, push to speaker, back wide
  var cx=0.0;var cz=4.35;var cy=1.32
  if t>0.8 and t<3.4:cx=-0.55;cz=3.7
  elif t>=3.4 and t<6.2:cx=0.0;cz=3.7
  elif t>=6.2 and t<9.2:cx=0.55;cz=3.7
  cam.look_at_from_position(Vector3(cx,cy,cz),Vector3(cx*0.55,1.02,0.2),Vector3.UP)
  for gi in girls.size():
   var g=girls[gi];var d=g.d
   if g.ap and d.anim!="" and g.ap.has_animation(d.anim):
    var anim=g.ap.get_animation(d.anim)
    if not g.ap.is_playing():g.ap.play(d.anim)
    g.ap.seek(fmod(t,anim.length),true)
   var speaking=(t>=d.start and t<d.start+2.3)
   var env=env_data[d.name];var idx=int((t-d.start)*30);var v=0.0
   if idx>=0 and idx<env.size():v=float(env[idx])
   var blink=0.0;var bt=fmod(t+gi*1.37,3.1)
   if bt<0.24:blink=sin(bt/0.24*PI)
   # weight shift / breathing on whole body, walk-in-place sway for Megami (no clip)
   g.inst.position.y=sin(t*1.7+gi*2.0)*0.008
   g.inst.rotation_degrees.y=sin(t*0.55+gi*1.8)*5.0+(6.0 if speaking else 0.0)*sin(t*1.3)
   g.inst.rotation_degrees.z=sin(t*0.8+gi)*1.2
   for sk in [g.sk[0]]:
    # arms: bring A/T pose down + talk gestures (only Megami needs full down; others gesture overlay)
    var down=0.95 if d.name=="megami" else 0.55
    var gest=(0.35*v+0.12*sin(t*3.1+gi)) if speaking else 0.05*sin(t*1.4+gi*2.0)
    rot_bone(sk,d.sh[0],Vector3.FORWARD,down+gest)
    rot_bone(sk,d.sh[1],Vector3.FORWARD,-(down+gest*0.7))
    if d.sh.size()>2:
     rot_bone(sk,d.sh[2],Vector3.FORWARD,down*0.4)
     rot_bone(sk,d.sh[3],Vector3.FORWARD,-down*0.4)
    rot_bone(sk,d.fore[0],Vector3.FORWARD,0.25+gest*0.8)
    rot_bone(sk,d.fore[1],Vector3.FORWARD,-(0.25+gest*0.6))
    # head look toward speaker / camera, nod while speaking
    var look=0.0
    if not speaking:
     var sx=[-1.05,0.0,1.05][0 if t<3.4 else (1 if t<6.2 else 2)]
     look=clampf((sx-d.x)*0.35,-0.4,0.4)
    rot_bone(sk,d.head,Vector3.UP,look+sin(t*0.7+gi)*0.05)
    rot_bone(sk,d.head,Vector3.RIGHT,(0.10*v if speaking else 0.0)+sin(t*1.1+gi)*0.03)
    rot_bone(sk,d.neck,Vector3.UP,look*0.5)
    # jaw big lip-sync + blink
    rot_bone(sk,d.jaw,Vector3.RIGHT,v*0.55)
    for lid in d.lids:rot_bone(sk,lid,Vector3.RIGHT,blink*0.7)
   copy_pose(g.inst)
   if g.has("follow"):
    for fo in g.follow:
     var cur=g.sk[0].get_bone_global_pose(fo.bone)
     fo.node.global_transform=g.inst.global_transform*cur*fo.bind_bone.affine_inverse()*g.inst.global_transform.affine_inverse()*fo.bind_node
   # Megami mouth morphs
   if d.name=="megami":
    var mis=g.get("mis",[])
    if mis.is_empty():find_all(g.inst,MeshInstance3D,mis);g["mis"]=mis
    for mi in mis:
     if mi.mesh:
      for i in mi.mesh.get_blend_shape_count():
       var nm=mi.mesh.get_blend_shape_name(i)
       if "Mouth Open" in nm:mi.set_blend_shape_value(i,v*0.9)
  await process_frame
  root.get_texture().get_image().save_png("/home/hatch/alive2work/frames/f%04d.png"%f)
  if f%30==0:print("FRAME ",f)
 print("DONE");quit()
