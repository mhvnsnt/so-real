# Universal walk / facing / camera standard (all models, 2026-12-20)

Root cause of the crab-walk/back-to-camera proofs: facing was set
empirically toward a fixed camera while velocity ran along the road,
perpendicular to facing; side-by-side offsets were also placed along the
walk direction, so one girl walked ahead of the other.

## Law
1. Facing == velocity. Never aim a walking model at the camera.
2. Detect the model's forward axis at yaw 0 from the source rig
   (Kiriko/Adri GLB roots: forward = -Y (measured ROOTDBG still)). For forward -Y and unit walk
   direction D=(Dx,Dy): yaw = atan2(Dx, -Dy), because
   Rz(yaw)·(0,-1) = (sin yaw, -cos yaw). Gate: dot(facing, velocity) > 0.99,
   asserted in scene code, printed every build.
3. Side-by-side offsets go on the perpendicular of travel, never along it.
4. Camera stays in the front hemisphere: dot(cam - centre, facing) > 0,
   asserted per frame. Default proof shot: front 3/4 tracking backward
   ahead of the walkers, faces/talk readable, street/buildings behind them.
5. Gait phase comes from distance travelled / stride-cycle length
   (phase = dist/1.02 · 2π here), arm swing opposite the same-side leg,
   so feet do not skate and hands swing front/back in body space.
6. Sole height from the real ground/road surface data every frame;
   sampled clearance printed, no guessed placement heights.
7. World lighting is real engine lighting (Cycles sun + Nishita sky (Eevee aborts headless, no EGL),
   shadows, GTAO, bloom) over textured materials with bump; flat
   Workbench shading is not a show proof. Stand-in geometry on real
   Leonida layout data is labelled; no GTA VI meshes are held in
   Save Garage and none are claimed.
8. GLB roots import in QUATERNION rotation mode: writing rotation_euler
   without forcing XYZ mode silently does nothing and the model keeps its
   source orientation regardless of the computed yaw. Force the mode (or
   write the quaternion) and print the root Y axis + camera position as a
   gate; eye-check a still before rendering the clip.
