# Art direction recipes

Use these as experiments in the visible shot. Keep the seed, camera, resolution, timestep and comparison phase fixed unless they are the variable under test. Record the original value. A modest relative change, for example 10% of the current value, is often enough to assess direction. On a 40% slider this means 44%, a change of four percentage points. Use a visible small step for zero-valued controls.

## Direct a short cinematic burst

1. **Timing pass.** Observe ignition, peak silhouette, transition to smoke and tail. Choose the frame the effect must hit and when the subject must become readable again. Set Simulation Repeat beyond the tail for review. Gate Emitter Volume activity to avoid a continuous column. Confirm the empty lead-in and cutoff.
2. **Silhouette pass.** Check source placement against the proxy in two views. Adjust the connected primitive footprint first. Compare Simulation → Combustion → Expansion on a fresh pass. Watch peak width against a prop, contact at the ground and whether the volume reaches a domain wall.
3. **Motion pass.** If the result balloons uniformly, introduce slight asymmetry with offset shapes or a short secondary source, then compare large vorticity. Keep distinct lobes readable. For a directional sweep use a local masked force. Check the back of the effect from the side.
4. **Flash pass.** If motion is approved, pause at peak. Test Shading → Flames → Flames density scale or the corresponding flame shaping controls. If the flash lasts too long in the simulation, inspect the source gate and flames dissipation instead. Recheck the transition at normal delivery speed.
5. **Tail pass.** Identify generated vs directly emitted smoke. Compare smoke at a fixed early and late frame. Tune dissipation for persistence and buoyancy or wind for clearance. Compare the silhouette against the actual background.
6. **Detail pass.** Add breakup or a separate particle accent only when the main read works. Recheck at delivery resolution and from the output camera. Preserve an approved take before exploring another direction.

## Translate notes without disturbing approved work

| Artist's note | First experiment | Acceptance check |
| --- | --- | --- |
| Keep the flash, let smoke linger | Key the original multiplicative smoke loss through the flash, then reduce it slightly. Check subtractive loss if wisps vanish abruptly | Peak stays similar and thin tendrils survive later. Check for extra occlusion |
| Darker smoke, same shape | Pause. Adjust smoke shading or incident light before density generation | Same edge and timing, more contrast on the plate. For VDB apply the look in the receiving renderer |
| More smoke after the flash | Compare Generated smoke. If it hides the flash too early, gate a separate smoke source later | Subject reads at peak and becomes obscured on cue |
| Make the fire brighter only | On a held frame raise flame remap or density scale. Check exposure clipping | Smoke and background values remain consistent |
| Broader, less vertical | Widen the source along the desired axis, then separately test reduced rise | Wider footprint without simply hitting the ceiling |
| More weight and scale | Slow the perceived rise, favor large rolls, reduce fast fine noise | Track a large curl against a known prop through several frames |
| Less like a mushroom | Check sustained injection and excessive upward pull. Introduce uneven timing or sideways flow | Symmetry breaks while the requested silhouette stays readable |
| More detail without changing timing | Compare restrained Volume Processing sharpening first | Inspect fine edges for ringing and later frames for shimmer. Retest a VDB if delivering grids |
| Reveal a person or product | Align the proxy, then choose between real flow around it and a render holdout | Check near and far edges and the alpha in motion |

## Other starting points

**Continuous fire.** Start with a low, irregular footprint and uninterrupted emission. Confirm the heat and flame channels exist. Tune height by observing rise, cooling and source activity separately. Use large motions first, then modest noise near the tips. Keep the base attached to the surface. Avoid flat white cores by checking the remap range before changing global exposure.

**Drifting smoke or fog.** Begin with broad low-rate density, gentle Wind and a slow fade. Use Colored Smoke if independent source colors are needed without combustion. For a low layer check weight, floor boundaries and vertical motion. Preview backlit and front-lit, then check if the VDB threshold removes the faint edges.

**Ground dust.** Use a shallow source just above a colliding floor, short activity, no unwanted flame emission and lateral motion. For a circular roll try a toroidal force with a local mask. Stagger a few small puffs along contact positions. Compare the leading edge at first contact and the trailing haze after the object passes.

**Moving trail.** Verify imported motion before adding smoke. Attach a primitive through Import's mesh or bone control and the emitter's Import control, or emit directly from a masked mesh. Check inherited axes and offsets. If smoke races with the object, test lower velocity transfer. If separate stamps appear, inspect distance traveled per step versus source size and sampling rate.

**Sparks and embers.** Separate particles from the fluid while tuning. Start at the action, spread the initial velocities, and vary lifetime and size. Compare flow-following and independent falling behavior. Confirm particles fade rather than end in a synchronized pop. Recheck occlusion after combining with the volume.

**Live handoff.** State which variable changed and where to look. For example, “Smoke loss went from 40% to 30% per second. Watch the left edge after frame 50. The shot is looping and the edit is unsaved.” Use actual readbacks and observations only.
