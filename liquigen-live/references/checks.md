# Operator verification and local example

Use a separate test take for practice. Distinguish observed results from recommendations based on the [JangaFX manual](https://docs.jangafx.com/liquigen/). Retest after a major version, GPU, preset or frame-rate change.

## Example verification run

The filenames below describe a test run. The example files are separate from the skill. Use the practice stage instructions below to reproduce the setup in a fresh take. Preserve any open scene with unsaved changes.

- **Live Workshop.liquigen** is a working Small Trickle take. The emitter uses Continuous Generation with a keyed activity interval. Its Fixed direction is (1, 0, 1). Speed changed from 1.00 to 0.65 m/s. A reset and replay showed a lower arc and a nearer landing. In Favorites look for Speed, PIC/FLIP ratio 70% and Absorption strength 0.4253. Read actual settings before changing them.
- **Set/Stage.blend**, **Set/Set.fbx** and **Set/Set.json** hold PourCam, a 68 mm tall splitter and a smaller marker on the left. The camera position is (0.145, −0.475, 0.234) m. Use the active imported camera, shown as Camera 2 in the run. The image export selector was changed separately. Match image aspect before direct renders.
- The final solve used 0.002 m cells, 120 Hz, four sub-steps and a five-second reset. A 64-step mesh export starting at zero with stride 1 produced **Cache/Splitter.abc**. Blender at 120 fps read frames 0 through 63. All 64 frames had finite point velocities and distinct count/bounds signatures. The LiquiGen playhead showed 64 at export completion.
- **Return.blend** references that cache. Keep Cache beside the file. **Proof.png** shows Blender frame 58 with the original camera, a new water shader, copper-colored proxies and a studio plinth. Judge the arc breaking over the taller obstacle and the smaller reference at left. The static Blender source starts at 1. The review uses the cache's own 0–63 range. Establish the anchor explicitly on a moving shot.

## Recreate a stage elsewhere

On a host with Blender use the executable and skill variables from [transfer](transfer.md). The demo helper needs a fresh background process with no .blend supplied.

```powershell
& $blender --background --factory-startup --disable-autoexec --python-exit-code 1 -P "$skill/scripts/to_liquigen.py" -- --demo --out 'LG/Practice01/Set'
```

Without scripts use two closed boxes in a new Blender file. Use dimensions and center in meters. Splitter is (0.026, 0.046, 0.068) at (0.024, 0, 0.034). Left reference is (0.014, 0.016, 0.024) at (−0.100, 0.045, 0.012). Aim a 48 mm camera from the position above at (0, 0, 0.065). Export selected meshes and camera. Start a Small Trickle copy, inspect its scale and match the controls above. Import both meshes and the camera, wire the second collider, reset and inspect contact. A different template version may require repositioning.

## Acceptance exercises

| Exercise | Pass condition |
| --- | --- |
| Live edit and undo | Record a control, adjust, commit, replay and restore. The value and viewport both respond and the old effect returns on a fresh pass |
| Collision | Hold resolution and source fixed. Compare enabled and disabled obstacle from reset. Fluid deflects at the expected side and the original floor still works |
| Timing | Key a 12-step feed, inspect on/off boundaries and replay twice. Confirm the feed stops while runoff continues |
| Thick liquid | Compare numerical damping and true viscosity. Verify the intended coil and no instability at contact |
| Surface | Compare particles against the reconstructed edge for multiple frames. Fix flicker without removing intended droplets |
| Whitewater | Isolate crest and trapped air separately. Verify face visibility, particle lifetime and successful transfer of the requested groups |
| Moving plate | Match start and late camera landmarks, contact, output aspect and actual cache duration |
| Image | Open a saved EXR in the intended compositor. Check channel names, highlight range, transparent edges and holdouts on light and dark backgrounds |
| Delivery | Reopen the receiving scene with linked assets. Check an early, contact and late frame and the final shot camera |

The local demonstration covered live speed editing, static FBX meshes and camera, collision, animated mesh export and Blender readback. Moving imports, whitewater transfer, viscosity looks, direct multi-pass EXR and game delivery remain shot-specific tests. Report the actual take, controls, rates, range, output paths, checks completed and remaining uncertainty.
