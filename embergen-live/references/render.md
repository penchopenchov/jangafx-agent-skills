# Shading and image delivery

## Separate the stages

Freeze a representative moment with Pause. Compare at the same camera and zoom. Capture a reference before changing light, exposure or display transform.

1. **Volume Processing** changes field values after the solve. Compare with post processing disabled first. Sharpen can restore edge contrast or create halos. Dilate can grow or erode a silhouette. Velocity-based blur can soften fast-moving edges. Check Post Modulation curves per channel. These changes reach a VDB connected here, so check for double blur in the destination.
2. **Shading** changes the appearance of those fields. Check smoke visibility, density response, color and light contribution. On flames check rendering enabled, the field driving coloration, range, ramp and opacity. In the tested simple UI, Flames density scale is useful for a quick brightness comparison.
3. **Lighting** gives the plume depth. Begin with a directional key from the plate's light side. Inspect the shadow side. Add ambient fill only as needed. Test backlighting to reveal transparent wisps. Compare scattering with and without emission influence. Larger scattering radius spreads light through more smoke. Inspect AO and occlusion if the core goes muddy. Adjust one contributor at a time.
4. **Scene** sets exposure and tonemapping. Check the high end of the flames and the dark smoke separately. Compare a neutral view before adding style, bloom or vignette where available. Record viewing transform and background when comparing in a compositor.
5. **Render** controls capture. Preview the selected node, pass, crop and resolution in the Render tab. Check the actual output at full size for stepping, aliasing, banding and clipped edges.

### Read a field before recoloring

Open the [histogram](https://docs.jangafx.com/embergen/pages/references/How-To%20Guides/histogram.html) for the relevant field. Horizontal position represents value and bar height represents voxel count. Empty space can dominate the zero bin. Inspect the occupied range at the rising, peak and tail frames. Place gradient transitions inside that range. If all the fire is one hue, check remapping and clamping. If using an external gradient, follow the Color Gradient output into Shading's Fire Color input and check the selected coloring method. Restore the previous mapping if the hottest areas lose separation.

## Export one verified image first

1. Follow the intended Camera wire into the Render node. Match the plate's resolution, aspect and crop. Check clipping and backplate visibility. Confirm whether the set should appear, occlude, cast shadows or be absent. Preview both RGB and alpha.
2. In Render Passes → Mapping, identify each **source**, **destination** and channel connection. Add the required passes. Drag individual channels to the desired destination inputs if needed. Name destinations clearly and inspect the example filenames. A source without a destination may produce no usable file.
3. Choose Sequence for separate frames. For HDR work select EXR and enable HDR on the appropriate sources where offered to bypass tonemapping. Confirm the receiving app reads multilayer or multipart EXR before committing. Otherwise use separate files with unique pass names. Treat masks, vectors and depth as data.
4. Set a fresh local directory, first frame, count 1 and stride 1. Check numbering and the computed output path. Use that node's Export Now. Open the actual output and verify dimensions, channels, alpha convention, range and colors. Then set the intended range and verify the first, peak and last files.
5. For shots with warm-up, ensure the simulation has the intended history at the first delivered frame. Compare a short sequence against playback before committing the full budget.

See [render pass mapping](https://docs.jangafx.com/embergen/pages/references/How-To%20Guides/render_passes_mapping.html) and the [Render node controls](https://docs.jangafx.com/embergen/pages/references/node_list.html).

## Choose passes for a reason

| Need | Starting setup and check |
| --- | --- |
| Match the reference | Keep Render All as a beauty reference. Compare Render Viewport if helpers or background differ |
| Grade fire independently | Inspect Smoke, Emissive and Scattering. Compare the recombined result against beauty. Avoid adding emission a second time to a combined pass |
| Objects crossing in front | Use shape holdout and check real cutouts in alpha. A collider alone does not define a matte |
| Sparks separately | Use two Render branches with complementary Render Volume / Render Particles flags. Match cameras and check mutual shadow and occlusion settings |
| Depth or motion blur | Set depth min/max to bracket the action. Inspect near/far clipping and vector direction with a known move. Avoid duplicating baked blur |
| Relight in engine | For Six Point, verify the top/left/right and bottom/back/front channel assignments, space convention and background mode against the receiving shader |

**Alpha test.** View the sample over black, white and a midtone. Premultiplied compositing uses `RGB + background × (1 − alpha)`. Straight compositing multiplies foreground RGB by alpha first. EmberGen can carry additive fire in RGB even where premultiplied alpha is zero. A pipeline that drops transparent RGB can lose the flash. Check Emissive Alpha Mode or keep additive emission separate. Look for dark edges, bright halos and missing wisps. Do not apply the display transform twice.

## Flipbooks

- Decide usable frame count, intended loop seconds and engine fps. Capacity = columns × rows. A 4096 × 4096 sheet in an 8 × 8 layout gives 64 cells of 512 × 512 before padding. At 32 fps those 64 samples play for two seconds.
- In Render → Export choose Flipbook, enter the full sheet dimensions and grid. Frame the largest silhouette with room for the filter footprint. Check cell aspect and any per-frame crop behavior. Use matching settings for every auxiliary sheet.
- Verify numbering, sampling stride and the first tile in the target viewer. Check row direction, vertical orientation, edge bleed at lower mip levels, premultiplication and unused cells. For a loop play across the wrap repeatedly. For a one-shot clamp or stop at the last useful tile. See [timing](time.md).
