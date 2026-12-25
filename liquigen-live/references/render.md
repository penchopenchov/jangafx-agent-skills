# Lighting and delivery

## Light the liquid before changing the physics

Pause at a frame showing thin and deep areas together. Confirm Scene receives Liquid Mesh, lights and sky. Inspect the actual Liquid Appearance driver. The 1.0.3 Simulation node contains Liquid Appearance controls and can receive an external appearance. A Collider's Appearance affects the object. Select the correct branch.

1. For clear liquid check Refractive and the transmission tint. Raise Absorption strength slightly and compare color through different depths. If the whole image changes, check which material was edited and whether a preset replaced multiple controls.
2. Use a broad light or sky reflection to describe curvature, then a narrow back or side highlight to separate the rim. Check both light and dark backgrounds. Keep the ground or receiving surface visible for contact. Verify whether the sky or sun is driving a strong color cast.
3. Inspect reflectivity and highlight width before brightening the entire scene. For stylized opaque liquids compare diffuse color and a softer highlight. For luminous objects evaluate reflected light in the target render method. Check the color picker mode and alpha where applicable. See [color controls](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/color.html).
4. A physically shaded export to another application requires reconstruction there. Save a reference image alongside a mesh. A transparent water beauty includes the environment seen through it, and alpha by itself cannot reproduce the distortion of a replacement background.

## Choose and verify the renderer

Use the rasterized viewport for fast movement checks. Inspect shadows, sampling and antialiasing. Compare a paused path-traced frame for transmission, reflections and contact. On this installation Ctrl+T is bound to the path tracer. Wait for convergence. A dark glass stack can require additional bounces. Assess sample noise first, then compare denoising against small drops and animated shimmer.

If using photon mapping for caustics, establish a lit receiver and refractive path. Test a moderate photon radius. A broader radius trades sharp detail for less noise. More photons can improve clarity at higher cost. Inspect adjacent frames. Record exposure and tonemapping so the same transform is applied once in review.

Trace **Scene → Render → Export Image**. Check both Render node viewport settings and the corresponding settings on the image exporter. Scene, Preview and a saved file may differ. Use Preview with the correct exporter and pass selected.

## One-frame proof before a sequence

1. Wire Camera output to Scene → Cameras, then choose the intended camera in Export Image → Camera. Activate it and compare against the plate. Verify camera display resolution, export size, aspect, crop, clips and any backplate. An imported camera can be active in Scene while Camera 1 is still selected for output.
2. Choose Sequence. If Use camera's resolution is enabled, check the camera's own dimensions. Otherwise set Image Size. For shapes, choose Ignore, a regular mode or Holdout according to whether the object should disappear, appear, or occlude and cut alpha. Inspect foreground and background edges.
3. In Render Passes → Mapping follow Source channels to each Destination. Confirm names, channel count and RGB/alpha wiring. Use a combined view for reference. For independent grades test Diffuse, Reflect and Refract from the same rendering method. Match rasterized passes to a rasterized beauty.
4. Use EXR with RAW enabled on applicable passes for values before tonemapping. Inspect highlights and consider masks, normals and depth as data. Verify that the receiver accepts the selected single-layer, multilayer or multipart format. Keep per-pass filenames unique for separate files.
5. Use a new local directory and an occupied frame, count 1, stride 1. Inspect the expanded filename. Choose the target node's Export Now. Check the saved output over black, white and the real plate. Look for clipped highlights, double premultiplication, unexpected background and missing occlusion.
6. Set the required range. Check frame spacing, duration and the first, contact and last files. Compare energy and edge quality in motion. Never launch every output just to check one.

See [render pass mapping](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/render_passes_mapping.html) and the [Render and Export Image node controls](https://docs.jangafx.com/liquigen/pages/references/node_list.html).

## Other deliverables

| Need | Workflow and acceptance test |
| --- | --- |
| 2D flipbook | Columns × rows gives capacity. A 4096 square sheet with 8 × 8 cells yields 64 tiles at 512 square before padding. Match framing across all sheets. Inspect tile order, seams, alpha, edge bleed, unused cells and loop playback in engine |
| Mesh flipbook or VAT | If available select the intended engine and retain geometry, textures and metadata together. Test the supplied decoding setup, bounds, normals, velocity scaling, texture filtering and the last sample. Changing topology needs a compatible method |
| Whitewater | Export Particles with only the desired groups. Confirm liquid, foam, bubbles and spray individually in the destination. Check point radius or instancing, velocity and timing |
| Velocity field | Inspect Simulation Volume → Export VDB where available. Choose centered or staggered velocity according to the consumer. Record name and units. Verify the vector field with known flow. Use Export Mesh for a water surface |
| Editable surface in a DCC | Follow the [Blender workflow](transfer.md). OBJ suits static samples. Test Alembic for an animated surface |

A periodic emitter does not guarantee a seamless liquid loop. Test the actual last-to-first transition for level, flow direction, foam and reflections. For a one-shot use a nonlooping playback mode.
