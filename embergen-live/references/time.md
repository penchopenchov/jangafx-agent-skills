# Time and animation

## Know which clock is moving

Inspect the blue playhead, physics position, Sync, Autokey, loop dropdown and Simulation → Time Control. Playback speed on the desktop can fall below the simulated rate. Use frame numbers, not wall time, to judge the shot.

| Goal | Setting | What to observe |
| --- | --- | --- |
| Keep watching a one-shot from its initial state | Simulation → Repeat | Yellow repeat frame after the tail. Verify the domain actually clears on restart |
| Cycle animated controls while smoke accumulates | Timeline Loop | Blue bounds replay key animation as physics continues |
| Produce a seamless continuous plume | Loop Simulation | Pink bounds, two intervals and a blend. Judge the rendered seam |
| Animate the camera around a fixed cloud | Freeze Simulation | Volume stays fixed while other timeline controls advance. Restore afterward |
| Compare lighting | Pause | Both motion and time held |
| Compute an export without an accidental restart | Check repeat, timeline and freeze settings against the intended range | Step through the reset boundary if it lies near the export |

R can restart at loop bounds. Ctrl+R restarts from the beginning. Check the resulting frame and play state. For a precise comparison reset while paused, use Z for single steps near the event and inspect the simulation position. Turn Sync on when comparing playhead and simulation time if appropriate. Dragging the playhead can show a keyed position on a stale cloud.

## Align a shot

- Record source start, first event, end, fps including fractional fps, Simulation Timestep in Hz, Import → Playback override and delay, Camera backplate rate and each output's stride. Choose a known sync event such as the first frame a door clears the source.
- For one-to-one frames use equal rates and stride 1 where appropriate. Changing Timestep affects simulation behavior. Reset and recheck. When the solver runs at 60 Hz and the asset at 30 fps, two solver steps correspond to one source frame. Test output stride 2 and read the files back at 30 fps.
- General check for constant rates and no retiming is `step = anchor_step + (frame - anchor_frame) × Hz / fps`. At 24 fps and 60 Hz the ratio is 2.5. No single integer stride matches. Use a compatible rate such as 48 Hz with stride 2 if the shot permits resimulation, or plan explicit time resampling. Never round 2.5 to a constant stride.
- A constant offset suggests start frame, numbering or delay. Accumulating drift suggests rates or stride. An abrupt jump suggests loop, clip, disabled animation or missing samples. Compare a second landmark late in the shot. Confirm filenames separately from the simulated times.

### Worked example for 24 fps delivery from a 60 Hz preview

For shot frames 1–5 aligned to step 0, the ideal sample positions are 0, 2.5, 5, 7.5 and 10. Alternating integer jumps causes uneven motion. Decide whether the preview motion or exact whole-frame sampling takes priority.

- **When a fresh solve is acceptable**, save a separate take. Set Simulation → Time Control to 48 Hz if offered. Set Import → Playback and the backplate to their actual 24 fps. Convert existing step-based keys, loop bounds and start times by elapsed seconds, then check the event visually. Set stride 2 on Render and Export VDB with contiguous numbering. Request a short test starting at step 0. Check steps 0, 2, 4, 6 and 8 against frames 1–5 and verify actual file count. Compare the flash, collision and tail against the 60 Hz reference before accepting the new motion.
- **When the 60 Hz motion is locked**, preserve that take. Export consecutive 60 Hz EXRs and grids at stride 1. For image delivery, interpret the source at 60 fps on a 24 fps timeline in the compositor, enable its temporal interpolation and inspect half-step frames for ghosting. For a grid-based composite, use a matching 60 fps scene copy with animation retimed by elapsed seconds, render at 60 fps and conform those images together. A Blender volume sequence alone does not interpolate grids at half steps. If actual native 24 fps grids are mandatory, plan a compatible re-solve or validated volume resampling. Do not relabel a 60 Hz cache as 24 fps.

See [JangaFX timing FAQ](https://docs.jangafx.com/embergen/pages/FAQ.html).

## Key a single impulse

Example on a new take, using frames in EmberGen. Goal is emission only on frames 10 through 15. Adjust for the shot's time origin.

1. Pause. Record Autokey and snap. Find Emitter Volume → Activity. Use the override icon by the activity switch to choose **Timeline Override**. Watch for a key automatically created at the current playhead. Verify the correct track appears and inspect any existing keys.
2. Use Shift-click on the track at a frame to add a key. Set the track value at that key. Alternatively deliberately enable Autokey and change the exposed control at the target frame. Confirm the key marker each time. Use whole-frame snapping for switches.
3. Set off at 0, on at 10 and off at 16. Use Constant interpolation for a switch. The left key controls the interval to the next. Set continuation to Play Once and check the emitter's own burst cycle. Restore prior Autokey after editing.
4. Fit the keys or maximize Timeline. Check around 9/10 and 15/16 for the switch and first visible emission. Replay from reset through the tail. Material already emitted can remain visible after cutoff. Inspect other emitters if fresh material persists.

For a simple periodic source use Duration of burst and Time between bursts in seconds. A zero rest interval produces continuous output. For a one-shot make the rest longer than the review interval or key activity. For ramps choose Linear for uniform change, Smooth for easing, Bézier for hand-directed timing. Inspect the curve for overshoot. Middle-drag pans the timeline and Ctrl+wheel zooms near the cursor. Check continuation modes including Ping Pong if motion reverses.

See [keyframe animation](https://docs.jangafx.com/embergen/pages/references/How-To%20Guides/animation.html).

## Drive repeated details

Choose **Pin Override** to expose a parameter input. Connect a compatible modulation node. For example, drive a primitive's Position with Mod Oscillator, disable waveforms on X/Y for vertical bobbing, and constrain the Z range around its existing height. Read connected component ranges and signal preview. Scalar controls use X. Inspect any other targets sharing this modulator before tuning it.

A remapping curve changes input-to-output response. Check axis labels because the input may be age, speed or density rather than time. Expand the editor, add a point by double-clicking inside the curve, and compare the low, mid and peak response. Restore the original curve if it clips the tail.

See [parameter modulation](https://docs.jangafx.com/embergen/pages/references/How-To%20Guides/modulating_parameters.html) and [curve editing](https://docs.jangafx.com/embergen/pages/references/How-To%20Guides/modulation_curve.html).

## Loop and variation tests

For continuous loops allow warm-up. Use a source and forces stable across both intervals. Inspect each interval independently if available. Try Static Blend with Linear for a simple transition or Dynamic Blend with Quintic for continuing motion. Check opacity dips, doubled features, lighting, looping keys and particles across the wrap. Play the exported last few samples directly into the first few. Exclude an identical end frame if it introduces a hold.

For deliberate variants, preserve the chosen take. Shift-click the override icon for Randomize and inspect **Randomized** for existing seeds. Lock unrelated axes and ranges. Change a single seed first. In File → Export Variations choose target nodes and a small count. Put the literal EmberGen variable `$(variation)` in the output directory or filename, check resolved names and isolate the test. Confirm distinct files and retain the project matching the winning seed. See [randomization](https://docs.jangafx.com/embergen/pages/references/How-To%20Guides/randomization.html).
