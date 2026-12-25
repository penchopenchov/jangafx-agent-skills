# Blender → LiquiGen → Blender

## Define the shot

Record source file and take, units, origin, up axis, one known width, an asymmetric landmark, camera pose, lens, sensor fit, clip planes, resolution and pixel aspect. Write down fps including fps_base, first source frame, first contact, a late event and intended delivery range. Keep the active project safe. Choose a fresh local folder per take and retain external files beside the project.

## Blender to FBX

**Manual.** In a copy, create closed proxy meshes for the objects that displace liquid. Give walls thickness and check normals, mirrored transforms and openings. Avoid coplanar duplicates. Preserve a hollow vessel's cavity. Keep render-only detail out. Export selected mesh proxies and the active shot camera as FBX with modifiers evaluated as appropriate. Bake moving geometry transforms and camera motion. Use OBJ for static geometry or test Ogawa Alembic for deforming assets. Verify deforming topology separately.

**Optional helper.** Put visible selectable meshes into `LG_COLLIDERS` in the saved shot. Set its active camera. The script exports selected proxies with the camera if present, writes `Set.fbx` and a `Set.json` manifest, and refuses existing targets. Background Blender sees the last saved file. Use a new saved shot copy if you need unsaved edits included.

From the project directory in PowerShell, substitute the installed paths, shot and output folder. Other hosts can invoke Blender with equivalent paths.

```powershell
$blender = 'C:/Program Files/Blender Foundation/Blender 4.3/blender.exe'
$skill = "$HOME/.codex/skills/liquigen-live"
& $blender --background --factory-startup --disable-autoexec 'Shot.blend' --python-exit-code 1 -P "$skill/scripts/to_liquigen.py" -- --out 'LG/Take01' --animated --require-camera
```

Keep `--animated` if the camera or any proxy moves. Omit for a static set and camera. Use `--collection` for a different group. Check the manifest's camera, mesh names, fps, frame range, meters per unit and initial bounds in Blender units. Watch for rigs dependent on unavailable drivers or constraints. The script's initial bounds are a sanity check, not a swept volume. For a stand-alone test see [practice setup](checks.md).

Use `--require-camera` for a camera match. Omit it for geometry-only transfers. The manifest's first_camera and render_gate record a reference pose, lens, sensor, shift, clipping and image dimensions. Check actual projections at more than one frame, especially with lens shifts, animated focal length or non-perspective cameras. Keep the original Blender camera for the final return.

## Import and control

1. In LiquiGen use File → Import to add the FBX or switch the existing Import node's Asset path. Reimport after an intentional asset update. Check the relative path, expected mesh list and camera pin. In 1.0.3 the imported meshes initially had **unchecked** boxes. Enable the intended objects. Select All only for a dedicated proxy set.
2. Use Geometry for the full selected set, or configure Mask outputs to separate a nozzle from a vessel. On 1.0.3 four mask outputs were visible. A masked subset can drive a separate collider or source. Check that an emitter does not occupy solid geometry.
3. Drag Geometry to blank graph space and choose Collider. Wire Collider output → Simulation Colliders. Preserve existing floor/container wires. Check activity, inversion and Show. Use the same pattern for an emitting subset with Emitter → Emitters.
4. Check a known dimension and the ground from two views. Preserve placement. Before applying any import pivot, scale or rotation, record it and plan its inverse. For simulation geometry inspect Diagnostics → Models → Show SDF. In Asset compare Relative Resolution against simulation resolution, or lower the Absolute voxel size. A good polygon display can hide a sealed opening in the collision field.
5. Drag Import Camera to blank space, choose Camera → Camera and verify Camera Control. Activate it for Scene. Confirm position and framing. For images also wire its output to Scene → Cameras and select it under Export Image → Camera. The preview gate may be square until the camera display and output aspect are set. Compare plate landmarks before applying yaw/pitch/roll offsets.
6. For motion select the correct clip, enable Animate and check Playback delay, duration, looping and fps. Where enabled, Import → Control exposes specific mesh or bone transforms for compatible nodes. Check inherited axes and offsets. Inspect early and late frames as described in [timing](time.md).
7. Replay after connecting. Confirm deflection before celebrating placement. Compare the stream just before contact, first splash and eventual runoff. Save the linked take and verify every export destination.

See [JangaFX geometry import](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/import_animation.html) and [camera import](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/camera_import.html).

## Export and read back

1. Select the branch. In 1.0.3 drag Simulation → Mesh into empty space, choose Export → Export Mesh. In a build with a Meshing node use its Mesh output. Check meshing is enabled. Leave the optional Transform input empty for the unchanged metric origin used here. If transforms changed, test a known marker before applying a second correction.
2. Choose Alembic, enable Export velocity for downstream blur. If Convention is available, use Blender (m) for a metric shot. The 1.0.3 test offered Alembic and Export velocity without that menu. Check the receiver's units, native velocity name and time basis. See [format conventions](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/alembic_convention.html).
3. Save the project before using `$(projectdir)\Cache`. Set a unique filename stem and check the expanded .abc name. For initial testing choose a few occupied steps, stride 1. Check actual start and duration. Use Export Now on that node. A single .abc can contain the whole animation. Check disk space before full export. The tested 64 samples cost about 2.05 GB at 1 mm cells without obstacles and 560 MB at 2 mm with obstacles. These are different scenes, not a scaling law.
4. In a Blender shot copy set fps first. File → Import → Alembic. Avoid replacing the shot range unless intended. Inspect the Mesh Sequence Cache modifier, world placement, dimensions, start, timing and attribute list. For a single archive leave separate-file Sequence off. If frame 1 must read cache time 0 at matching rates, test Frame Offset 1. Blender subtracts that offset. Compare two landmarks. Check that Override Frame has not frozen playback.
5. Test velocity motion blur with a short shutter and a known moving edge. The verified Blender 4.3.2 cache used `.velocities` and Second, exposed as a `velocity` point vector on evaluated geometry. Inspect the actual file. Water surfaces change vertex count, so avoid relying on fixed-index interpolation. See [Blender Mesh Sequence Cache](https://docs.blender.org/manual/en/3.3/modeling/modifiers/modify/mesh_sequence_cache.html).
6. Rebuild a water material with Principled BSDF, transmission near one, IOR near 1.333 and low roughness as starting choices. Light with a broad key and strip reflections. Check the original camera, object occlusion and waterline. Save the return scene under a new name, make external paths relative and reopen it to test the package.

In the local example, the same stride-1 archive read as 0–63 at 120 fps and 0–13 at 24 fps in Blender 4.3.2. The last 24 fps frame rounds beyond the last source sample. Check for a held end pose before choosing the shot range.

## Optional read-only cache test

```powershell
& $blender --background --factory-startup --disable-autoexec --python-exit-code 1 -P "$skill/scripts/check_mesh.py" -- 'LG/Practice01/Cache/Splitter.abc' --fps 120 --expect 0 63 --all --velocity --moving
```

Replace the example path and expected inclusive Blender range. `--fps` accepts fractions such as `24000/1001`. By default the checker samples first, middle and last. Use `--frames 24 32 48` to test selected occupied frames instead of `--all` if the shot legitimately begins dry. It checks nonempty faces, finite coordinates and world bounds. `--velocity` requires finite point vectors. `--moving` needs at least two distinct count/bounds states. Repeated signatures are reported for visual inspection. Motion within fixed bounds can be missed. The tool inspects evaluated Blender frames. It cannot certify raw sample count, collision correctness, smooth playback or final shading. Use it for mesh archives only.
