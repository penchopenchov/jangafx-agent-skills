# Art direction experiments

Choose one visible target and a reference frame. Keep the seed, source gate, gravity, camera and step rate fixed unless one is being tested. Record readback and compare the contact point, width, maximum spread and settling time. Restore the last good take if an adjustment changes an approved feature.

## Pour into a container

1. Fit the vessel and inspect its SDF in section. Make sure the cavity is open, base sealed and lip resolved. Use a hidden physical proxy if the display glass is too thin. Retain the visible hero glass in the receiving shot.
2. Position a small source inside the open nozzle and clear of its walls. Choose Fill for a smooth feed. Aim Fixed direction down or use Towards Target. Check the first active step before adding a moving nozzle.
3. Establish the contact point with speed and angle. Adjust footprint and rate for thickness. With Continuous Generation, a larger source can add volume faster than expected. Compare waterline rise over one second.
4. Key the feed to taper or switch off. Leave time for the last parcel to land. For a moving pour, review inherited velocity separately. Keep the vessel collider active through the tail.
5. Reconstruct the meniscus at delivery resolution. Check for a visible air gap between liquid and glass. Compare contact in the receiving renderer and in particle diagnostics before offsetting the mesh.

## Impact, crown and product splash

Use a Fill + Just once pool with headroom. Let it settle before impact. Use an animated collider for a product entering the pool, or a small separate liquid body for a droplet. Inspect the last dry step and first contact. Verify actual displacement, no initial overlap and no second unwanted fill.

- **Higher crown.** Compare incoming motion and pool depth one at a time. Check that sub-steps resolve contact before judging peak. Preserve the contact frame by pivoting timing changes around it.
- **Broad sheet with a clean rim.** Inspect energy loss, then test a small surface tension increase. Too much can retract the sheet prematurely. If particles form a continuous sheet but the mesh tears, switch to reconstruction controls.
- **Less spray around the label.** First isolate the whitewater layer. Restrict its source or adjust spray decay. For actual liquid occlusion change approach angle or use a short local masked force. Use a holdout only where the object should physically hide water.
- **Slow-motion hero moment.** Favor a sufficiently high Step rate with stable sub-steps. Export contiguous samples and choose a deliberate playback mapping. Check tiny droplets and topology changes without motion blur before adding shutter effects.

## Syrup, gel and drips

Work at product scale. Use a steady feed above the receiver, enable viscosity globally and adjust the source coefficient. Compare the strand folding at impact. Increase stickiness for adhesion. Dampen excessive chatter using the PIC/FLIP blend. Tune surface tension separately for the last hanging drop. If the strand vibrates, inspect resolution, sub-steps and viscosity convergence. A stalled blob can indicate excessive resistance, a clogged nozzle or too little feed. For a looping ribbon, animate a small circle in the nozzle position and observe how much velocity transfer is needed.

For spontaneous coiling, hold the nozzle stationary. Compare drop height and feed independently and inspect buckling where the strand meets the pool. A circular nozzle path deliberately forces a pattern and cannot establish spontaneous coiling.

## Waterfall, river and wake

- **Waterfall.** Use a broad thin source across a lip. Check sheet continuity and gravity before adding turbulence. Mask breakup below the lip to keep the feed smooth. Drain out of view below the pool. Use trapped-air diagnostics at the plunge and crest diagnostics on the turbulent outflow. Watch peak resource usage through a full run.
- **River.** Establish inflow and downstream removal. Compare level at fixed upstream and downstream markers after warm-up. Look for offscreen accumulation and unnaturally abrupt drainage. Adjust feed or drainage before increasing capacity.
- **Boat wake.** Establish a calm starting body. Move the closed hull through it and inspect the waterline and stern in sections. Check animation timing and displacement per sub-step. Localize whitewater at the wake. Adjust foam drag for travel and decay for length. Test the last frame for a wake cut off by an overly close drain.

## Fast direction table

| Note | First move | Preserve and check |
| --- | --- | --- |
| Land closer | Lower nozzle speed a little | Same angle and origin. Check arc and impact |
| Thinner without moving the hit | Reduce source diameter or generation density | Verify the stream still resolves and reaches the same point |
| More splash without more water | Increase FLIP contribution in a small step | Compare volume and late chatter |
| Same motion, cleaner surface | Adjust mesh smoothing on a held state | Inspect moving edges and retained volume |
| Foam lasts longer | Reduce foam decay | Preserve the source area and spray timing |
| Deep water should read darker | Increase absorption against a fixed environment | Check both shallow sheet and deep pool |
| Stronger highlight on the rim | Reposition an area light or sky reflection | Keep exposure and transmission fixed |
| Stop after one pour | Inspect activity gate, Reset Time and clip loop | Confirm a dry source while existing liquid settles |

For a handoff, report only observed comparisons. A useful description names the exact change and what to watch, for example “Speed went from 1.00 to 0.65 m/s. The lower arc now lands nearer the center. The take is paused.”
