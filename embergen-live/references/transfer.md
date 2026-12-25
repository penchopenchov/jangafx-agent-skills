# Blender and EmberGen shot transfer

## Establish a shot contract

Record source path and version, units in meters per Blender unit, world origin, up axis, known object width, asymmetric landmark, shot camera and lens, sensor fit, image dimensions, pixel aspect, fps, start/end and two visible sync events. Identify the frames the effect must cover. Choose a fresh local folder per take. Keep linked assets together and caches separate. Preserve the original .blend and any unsaved state.

## Blender → asset

**Desktop route.** In a shot copy, select a small set of visible, closed mesh proxies and the shot camera. Give floors and walls thickness. Avoid tiny bevels, hidden detail, duplicate surfaces and unnecessary internal geometry. Verify transforms, normals and scale. Export selected meshes and camera as FBX, applying mesh modifiers as appropriate. Bake motion for animated transforms. Keep the animation restricted to the shot. OBJ is useful for static geometry. For deforming meshes test an Ogawa Alembic and verify topology and sampling. Prefer FBX for the camera.

**Optional helper.** The included Blender Python script exports the saved scene's visible, selectable meshes in `EG_COLLIDERS` and the active camera if present. Use `--collection` to change the collection. It samples the first frame unless `--animated` is supplied for animation baking. It runs in a separate Blender process and cannot see unsaved changes. Choose a saved version that matches the shot.

From the shot directory in PowerShell, set the two paths for this machine. Replace the source and take names. Other hosts can supply their own executable and absolute script paths.

```powershell
$blender = 'C:/Program Files/Blender Foundation/Blender 4.3/blender.exe'
$skill = "$HOME/.codex/skills/embergen-live"
& $blender --background --factory-startup --disable-autoexec 'Shot.blend' --python-exit-code 1 -P "$skill/scripts/to_ember.py" -- --out 'EG/Take01' --animated
```

Keep `--animated` if either the camera or any proxy moves. Omit it only for a static set and camera. Always pass `--out`. Preserve existing takes by choosing new folder names. Read `Set.json` for camera, fps, frame range, units, mesh list and initial bounds in Blender units. Bounds describe the first frame only. If camera is null and one is required, set the active camera and re-export. Verify rig evaluation separately if the file depends on scripted drivers disabled in background mode.

## Asset → visible EmberGen shot

1. Protect the current project. In a working take use File → Import for `Set.fbx` or replace the intended Import node's Asset. Wait until the expected mesh and camera outputs appear. Check missing dependencies and disabled nodes before recreating a graph.
2. Route Geometry → Collider Shapes and Collider → Simulation Colliders. Set the target to the intended volume or particles. For selective emission use Import masks by mesh, bone or vertex color and wire only the emitting subset to Emitter Volume → Shapes. Do not fill a source entirely inside a solid collider.
3. Verify the known width, floor and asymmetric feature from two views. Preserve world placement. Scale and center to fit changes the relationship to world space. If the shot is too far from origin, record any translation, rotation, pivot and scale. Decide where each correction will be reversed.
4. Route Import Camera → Camera Control and Activate that Camera for Scene. For direct image output also connect it to the target Render node, check aspect and compare a plate overlay. For VDB return the original Blender camera renders the effect. Inspect clipping planes before changing orientation offsets.
5. For motion check Import → Animations → Animate and clip, then Playback → FPS override, frame delay and duration. Match Simulation Timestep, backplate rate and output stride to the intended mapping. Compare two distant frames and a point of contact as described in [Time and animation](time.md).
6. Fit the domain around the action and smoke travel. Hide helpers for judgment without disabling physics. Run a short contact test. Save the take with its assets accessible and recheck all export paths.

JangaFX documents [geometry and masks](https://docs.jangafx.com/embergen/pages/references/How-To%20Guides/import_animation.html) and [camera control](https://docs.jangafx.com/embergen/pages/references/How-To%20Guides/camera_import.html).

## EmberGen → OpenVDB

- Connect Volume Processing's VDB output to Export VDB. Post processing and remapping at this stage affect the grids. EmberGen lights, tonemapping and final shading must be recreated or delivered as images.
- For a metric Blender scene with one meter per unit, use meters and Z Up Right Handed. If the Import transform changed placement, wiring **that Import's Transform → Export VDB Transform** applies its inverse. Avoid a second inverse in Blender. A transform baked into proxies before import needs its own recorded correction.
- Enable `density` for smoke, `flames` for flame-driven emission and `temperature` when needed. Inspect actual grid names and case. Optional velocity may be one vector grid or separate scalars. Match the receiving renderer. For colored smoke confirm the offered color channels and test them before promising a color transfer.
- Start with remapping unchanged. A high threshold removes thin wisps. Check grid ranges before remapping, particularly if interpreting temperature. Export one occupied frame to a fresh path with stride 1. Read the actual filename. Absolute frames, numbering offset and file order can change the suffix independently of the simulation frame.
- Test a short numbered run before the full range. Verify count, suffix spacing, first and last event times, playback rate and storage. A normal sequence reader expects consecutive suffixes. Prefer contiguous file numbering when skipping simulation steps. Estimate disk use using several samples including the densest frame.

See JangaFX's [VDB export guide](https://docs.jangafx.com/embergen/pages/references/How-To%20Guides/exportVDB.html).

## Read back and light in Blender

**Optional check.** Use the same variables as above. Substitute actual paths. The first command reads one file. The second expects a separate 12-file take.

```powershell
& $blender --background --factory-startup --disable-autoexec --python-exit-code 1 -P "$skill/scripts/check_vdb.py" -- 'EG/Proof/cloud_0.vdb' --require density flames temperature
& $blender --background --factory-startup --disable-autoexec --python-exit-code 1 -P "$skill/scripts/check_vdb.py" -- 'EG/Take02/cloud_0000.vdb' --sequence --count 12 --all --require density flames
```

Supply the first file of an isolated numbered take. Sequence mode checks all matching file sizes and numeric gaps, then grid lists at first, middle and last unless `--all` is given. `--step` specifies filename increment, independent of simulation stride. The default required grid is `density`. A passing result verifies metadata only. Check meaningful values, alignment and timing visually.

1. Add a Volume from the VDB file in a copy of the shot. In Volume Data inspect the grid list. Verify the static sample's footprint and contact with proxies using the original shot camera and a side view. Check units and inverse transforms before applying a manual offset.
2. For a sequence enable Sequence and confirm Frames, Start, Offset and out-of-range mode. Confirm the first intended file actually loads at the shot anchor. If the suffix begins at zero, verify the first two displayed samples explicitly. Use Clip when the effect should disappear outside the range.
3. Connect Principled Volume to Material Output → Volume. Use the density attribute with a scalar multiplier. Avoid applying the same grid twice. Test smoke against a known light with emission zero.
4. Read the actual `flames` grid with an Attribute node's scalar output. Map through a color ramp for emission color and a nonnegative power curve plus multiplier for emission strength. Check that zero flames gives zero glow. Use temperature for physical color only after confirming its range and units. Test emission alone, then combined with absorption and scattering.
5. Render a small frame through the **original camera**. Check clipping, motion blur, shadows, color management and the plate. A valid file or wide inspection view cannot establish a final camera match. Package the verified sequence with the scene and test paths after moving it.

See Blender's [volume properties](https://docs.blender.org/manual/en/latest/modeling/volumes/properties.html?highlight=files) and [Principled Volume](https://docs.blender.org/manual/en/3.1/render/shader_nodes/shader/volume_principled.html). Socket labels can differ across Blender versions.
