# Verification playbook

## Diagnose from the nearest observable failure

| Symptom | Check in order |
| --- | --- |
| Value changed then reverted | Confirm correct node and units, field commit, range clamp, Autokey, Timeline/Pin/Randomize driver and any shared modulator |
| UI ignores a key | Look for a popup, hover state, text focus, wrong panel, file dialog or another operator. Read the tooltip before retrying once |
| Nothing visible in Scene | Active camera and clipping → View filters and simulation visibility → bounds and source intersection → playback and Freeze → active source and wires → channel emission → Shading visibility |
| Change appears to do nothing | Confirm the driving branch, active tab and displayed value. Restart physics, compare the same step, then check whether another source dominates |
| Flash becomes a continuous column | Check Activity keys, zero rest interval, other emitters, continuation and whether only timeline looping is enabled |
| Volume sliced flat | Compare with bounds in side view, solid wall flags and clipping planes. If only in Render, inspect crop and holdouts |
| Flow passes through geometry | Check shape wiring, active collider and mode, closed thickness in voxels, frame alignment and projection. Inspect motion transfer separately |
| Smoke moves when the object should stand still | Compare imported frames, inherited parent controls, emitter and collider velocity transfer, then wind and force masks |
| Playback crawls | Read stats. Lower viewport quality for expensive display. If simulation dominates, test a smaller grid at preserved world size, less upscaling or fewer particles in a preview take. Recheck contact before delivery |
| Render and Scene disagree | Check Render node and camera, pass, aspect, crop, shape/particle visibility, holdout and tonemapping. Inspect the saved output |
| Missing or overwritten layers | Inspect destination wiring, filename expansion, pass names, variation folders and the receiving app's EXR support |
| VDB loads but is empty | Check actual file for the intended time, grid list, threshold and remap. Test an occupied frame with simple density and lighting. Inspect object scale, location, sequence offset and camera clipping |
| Return is mirrored, shifted or tiny | Compare asymmetric marker and floor, meters per unit, axis conversion, zero position, Import transform and whether its inverse was applied twice |
| Motion drifts | Compare early and late landmarks. Check Hz, source fps, backplate, sampling stride, filename mapping and Blender playback rate |

## Practical proficiency checks

Use a separate working copy or an empty test project when practice is requested. Keep project data out of the skill directory. For each exercise capture the starting state, the intervention, the visible result and the restoration or named take. Mark anything unobserved as pending.

1. **Visible edit and reversal.** Pin a numeric control. Pause a populated volume, change flame shading, verify the value and compare the same frame. Restore it. Change a physics control, replay from reset, compare a named landmark and restore it. Pass when both the readback and the visual difference are established.
2. **Graph and contact.** Add a primitive and a collider from compatible pins. Compare contact with the collider enabled and disabled. Check both camera and side view. Pass when smoke deflects at the expected surface and the output stays connected.
3. **Timing.** Gate a source to frames 10–15, step around the cutoff, and observe two fresh repeats. Then test a continuous loop on a separate take. Pass when the burst stops feeding and the continuous sequence crosses its seam without a pop.
4. **Moving import.** Use a proxy with a known displacement and a camera with two distinct poses. Check the same landmarks in Blender, EmberGen Scene and Render. Pass when position, timing and aspect agree early and late.
5. **Image proof.** Export one small EXR with separate smoke and emission destinations. Open it in the actual compositor. Pass when the channels exist, holdouts cut correctly and the result over light and dark backgrounds retains the fire.
6. **Volume proof.** Export a short numbered cache spanning contact. Check grids, reopen as a sequence, render through the shot camera and compare onset, peak and tail. Pass when no samples are skipped and the ground and occluder align.
7. **Delivery.** Verify one requested output in its receiving app. Record take name, scene and asset paths, camera, fps, range, stride, sample filename, channels, alpha or grid convention, and any unresolved issues.

## Example verification run

The filenames below describe a test run. The example files are separate from the skill. To create a new stage with the [transfer helper](transfer.md), omit the input .blend and pass `--demo --out 'EG/Practice01'` after the script separator in a factory-startup background process.

- **Stage.blend / Set.fbx / Set.json** contain seven proxies and ShotCam. The set spans 7.4 m across and 6.2 m high. Look for the raised right marker and projecting left wall. The test domain used 256³ at 0.1 m with Z starting at ground.
- **Blender Stage.ember** used Camera 2 for the imported view. The original camera still fed Render. For direct image capture verify that wire and change it in a copy when appropriate.
- **Live Workshop.ember** was saved with Simulation Repeat at 128 frames and 60 Hz. The recorded controls were Generated smoke 15%, Flame intensity 40%, Expansion 20% and Flames density scale 100%. A visible live test raised smoke to 45%. Read the current values afresh. An open edited take may differ from the file.
- **Cache/Blender Stage_0.vdb** came from step 23 with count 1, stride 1 and absolute numbering off. The demo maps Blender frame 1 to simulation step 0. **Return.blend** used that static sample at frame 24, with density, flames and temperature present. **Proof.png** used a wider review camera. This proves a single-frame handoff only.

The Blender exporter also passed a separate Blender-to-Blender FBX check with a marker moving two meters. Animated EmberGen alignment, longer VDB sequences, EXR delivery and seamless loops require the shot-specific checks above.
