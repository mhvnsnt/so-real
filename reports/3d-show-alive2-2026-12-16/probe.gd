extends SceneTree
func load_glb(p):
 var d=GLTFDocument.new();var s=GLTFState.new();var e=d.append_from_file(p,s);print(p,e);return d.generate_scene(s)
func find_all(n,c,o):
 if is_instance_of(n,c):o.append(n)
 for ch in n.get_children():find_all(ch,c,o)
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
func hide(n,s):
 if n is MeshInstance3D and s in n.name:n.visible=false
 for c in n.get_children():hide(c,s)
func _init():
 var w=Node3D.new();root.add_child(w)
 var we=WorldEnvironment.new();var e=Environment.new();e.background_mode=Environment.BG_COLOR;e.background_color=Color(.16,.18,.2);e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR;e.ambient_light_energy=.7;we.environment=e;w.add_child(we)
 var sun=DirectionalLight3D.new();sun.rotation_degrees=Vector3(-40,-30,0);sun.light_energy=1.2;w.add_child(sun)
 var cam=Camera3D.new();w.add_child(cam);cam.current=true;cam.look_at_from_position(Vector3(0,1.3,4.2),Vector3(0,.95,0))
 var defs=[["kiriko",-1.2],["adri",0.0],["megami",1.2]]
 var insts=[]
 for d in defs:
  var inst=Node3D.new();inst.position=Vector3(d[1],0,0);w.add_child(inst);insts.append(inst)
  if d[0]=="kiriko":
   var b=load_glb("/home/hatch/workspace/3d-show-casting/fix2/kimiko-fixed.glb");inst.add_child(b);hide(b,"Kiriko Mesh")
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_body_hide.glb"))
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_2k26_thea_fitted.glb"))
  elif d[0]=="adri":
   inst.add_child(load_glb("/tmp/alive2/adri-complete.glb"))
  else:
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-ep1/models/megami-test.glb"));hide(inst,"Goggles")
 await process_frame;await process_frame
 for i in insts.size():
  var aps=[];find_all(insts[i],AnimationPlayer,aps)
  print(defs[i][0],"aps",aps.size(),aps[0].get_animation_list() if aps.size() else [])
  if aps.size():
   var a=aps[0].get_animation_list()[0];aps[0].play(a);aps[0].seek(1.0,true)
  copy_pose(insts[i])
  var sk=[];find_all(insts[i],Skeleton3D,sk)
  for s in sk: print(defs[i][0],"skel bones",s.get_bone_count())
 await process_frame;await process_frame
 root.get_texture().get_image().save_png("/tmp/alive2/probe-idle.png")
 print("saved");quit()
