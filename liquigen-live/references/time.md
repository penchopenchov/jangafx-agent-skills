# Shot timing and control

## Six clocks to check

1. Blender scene frames and exact fps including fps_base. Identify source start and an early and late landmark.
2. Simulation → Step rate in Hz. A step is a timeline sample. Sub-steps improve integration within that sample. A 120 Hz project with 4 sub-steps still has 120 timeline samples per second.
3. Import → Animations → Animate and selected clip. Under Playback check source fps or override, Frame delay, Duration offset and looping. Where available, moving the imported timeline bar shifts delay and trimming its end changes duration.
4. Camera backplate frame rate, start and duration. Align a visible impact with the proxy before simulating.
5. Export start, count, stride, numbering and any framerate compensation on **each** output. Inspect the rendered image timing and the mesh file independently.
6. Playback in Blender or the compositor. A rendered image sequence needs an interpretation rate. An Alembic archive already has time samples. Set the destination fps first and verify the interpreted interval.

For a single constant speed shot, `simulated step = anchor step + (shot frame − anchor frame) × Step rate / shot fps`. If frame 1001 maps to step 0, 24 fps at 120 Hz maps 1002 to step 5 and 1025 to step 120. Test stride 5 for images. At stride 1 retain all 120 Hz Alembic samples for time-based playback. If exporting fewer mesh samples, inspect **Compensate framerate** if available and check seconds in Blender. Applying a second speed conversion can double the retime.

At 60 Hz and 24 fps the ratio is 2.5. If resimulation is allowed, work in a take at 48 or 120 Hz and retime keys by seconds. Revalidate contact and splash. For locked motion keep the original cache, test a real-time read in Blender and render or conform at delivery fps. Alternating two- and three-step skips introduces uneven intervals. Check noninteger frames for holds on a topology-changing surface. Match a constant offset with the anchor or delay, growing drift with fps, and a sudden jump with resets or a trimmed clip.

## Replay and record

- Confirm the counter and play/pause icon. R may honor loop bounds. Use Ctrl+R for a full restart, verify the initial state, then play. On the tested system the visible reset and play buttons were reliable. Use Z near contact to advance one step. Despite a backward key binding, do not assume a stored history. Scrubbing a keyed object alone cannot establish correct fluid history.
- In 1.0.3 use Simulation → Simulation → Reset Simulation with Reset Time in seconds for repeated clean tests. Include the lead-in and tail. A five-second reset at 120 Hz spans 600 steps. Check this limit before a longer export. Timeline loop and key continuation can repeat controls. Confirm whether the liquid itself clears.
- Freeze Simulation can hold the fluid while other time-dependent controls continue. For a material comparison pause everything. Use Sync if appropriate to keep playhead and simulation together.
- Inspect Autokey and Timeline Recording before touching an animated value. Recording can produce a dense performance of live changes to exposed controls. Use it deliberately on a copy. Stop recording and review keys, then restore prior settings.

## Example of a 100 ms pulse

On a fresh source at 120 Hz, aim for twelve active steps, 24 through 35. Pause, inspect existing drivers and choose Timeline Override on Emitter activity. Verify the track appears. A first key may depend on preferences. Use Shift-click or double-click on the intended track to insert a key, set the value there and verify its marker. Alternatively enable Autokey deliberately and edit the exposed value at each desired time.

Set off at 0, on at 24, off at 36 with Constant interpolation and Play Once. Use frame snapping. Check that Just once is disabled for sustained emission. Replay from zero and inspect steps 23–25 and 35–37. Existing liquid will keep moving. Check the delay between source start and visible contact before aligning to a plate.

For moving sources choose Linear for constant travel, Smooth or Bézier for easing. The key at the left controls the following interval. Fit the keys, inspect overshoot, and avoid passing the emitter through an obstacle between keys. Verify loop or Ping Pong continuation on any reversing movement. See [keyframes](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/animation.html) and [interface](https://docs.jangafx.com/liquigen/pages/references/ui_reference.html).

## Repeated details and controlled variants

- Choose Pin Override to expose an input. Connect Mod Oscillator, inspect its signal and constrain each connected component range. For a side sweep, drive one lateral component and leave the others fixed. A scalar such as flow uses the first component. Check other targets sharing a modulator.
- For a remapping curve, read what the X axis actually represents. Try `x^2` in the Expression tab on a normalized 0–1 range if present. Verify the midpoint maps to 0.25. Curve remapping and time animation have different inputs.
- Range sliders use separate left and right numeric endpoints. Verify both after entry. For a variation set Shift-click the override control, inspect Randomized and constrain the intended ranges. Vary a turbulence seed before disturbing approved motion. In File → Export Variations select only the intended nodes. Include the literal token `$(variation)` in every destination path, preview unique filenames and test two takes before a batch.

See [modulation](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/modulating_parameters.html), [curves](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/modulation_curve.html), [expressions](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/expressions.html), [ranges](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/rangeSlider.html) and [randomization](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/randomization.html).
