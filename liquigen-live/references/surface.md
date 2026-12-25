# Diagnostics, meshing and whitewater

## Find the first stage that fails

Pause near the issue. Keep the shot framing for the reference and inspect contact side-on in a free view. Open Diagnostics via Shift+D and Stats via Shift+S if bound. Use the same visualization range across comparisons. Restore Realistic and the prior overlays afterward.

| Evidence | Interpretation and next check |
| --- | --- |
| No particles after a reset | Inspect source activity, shape, volume/surface choice, generation mode and collider overlap. Look for inverted drains or a frozen solve |
| Particles cross an apparently solid model | Inspect Models → Show SDF. Look for a filled opening or missing wall. Check source mesh closure, relative/absolute import resolution and motion per sub-step |
| Particles follow the desired path but the surface breaks | Inspect the mesh reconstruction on the same frames. Preserve the flow while adjusting surface controls |
| Surface exists in diagnostics but disappears when shaded | Inspect normals, transmission, environment contrast, camera clipping and what is wired to Scene |
| Mesh is fine in Scene but absent in Blender | Verify the exporting Mesh pin, meshing state, range, file, imported time and scale |
| Same point always stops with a warning | Read which resource reached its cap. Check active tiles, particles, triangles and whitewater separately |
| Pool loses volume | Disable intentional removal on a diagnostic copy. Compare particle occupancy against surface thickness. Inspect pressure convergence only after checking leakage |

### Useful overlays

- Hide Liquid Mesh while inspecting Liquid Particles. Pixel sizing makes thin streams readable. Compare velocity, age, viscosity or stickiness fields when available. A uniform field can indicate the feature is disabled or the display range is too broad.
- Mesh field shading can reveal triangles, speed, vorticity and curvature. Look for coarse triangles at the target distance and for a sharp velocity jump at the emitter. Use the normal display to inspect shading anomalies.
- Inspect a velocity slice through the object. Move the slice through the impact region. Normalized arrows show direction well but can hide speed differences. Check force masks if flow accelerates outside the intended zone.
- Inspect main and whitewater tiles separately. One tile covers 8 × 8 × 8 cells in the documented solver. Look for distant stray particles and hidden feeds. Stop or drain unwanted flow before increasing capacity. If particles are fine and only triangles overflow, adjust meshing cost or its budget.

See [JangaFX Diagnostics](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/diagnostics.html).

## Reconstruct the surface

**Local 1.0.3 path.** Open Simulation → Mesh. Check Meshing enabled and the connection to Scene. The tested preset used Higher quality meshing, Isotropic kernel, smoothing radius 1 voxel, erosion/dilation 0.5 voxels, open/close 0 and one smoothing iteration. These are reference values for Small Trickle. Compare the original and changed mesh on a still frame, then replay through the thinnest moving sheet.

- If a jet resembles beads, compare the particles first. If continuous, gently raise smoothing radius or add a small amount of dilation. Watch for joined gaps and inflated droplets. If the particles are genuinely disconnected, revisit resolution and emission.
- For rough pools, compare an extra smoothing pass. Inspect the meniscus, waterline and thin edges for shrinkage. Compare kernel options at fixed resolution if available. Excess smoothing can erase splash fingers and make a fast sheet look thick.
- For isolated holes, test Open/Close on a copy. Verify direction from the tooltip and visible response. Keep an intended break in a splash distinct from flickering holes across consecutive frames.
- For glass contact, compare the collision SDF, raw particles and reconstructed surface in that order. A mesh extending through a thin wall can be a reconstruction artifact. Check the contact from both sides before changing the dynamics.

**Builds with a Meshing node.** Follow its actual input and Mesh output. For calm water try Smooth SDF and then Smooth Mesh for facets. For viscous strands try Curvature Flow, a little dilation and Adaptive radius for sparse regions. Lower Min neighbors if thin regions are discarded. Check Snap to Colliders where offered. For engine delivery compare Simplification with droplet preservation against an unsimplified sample. Record peak triangle count. See [Meshing Tips](https://docs.jangafx.com/liquigen/pages/references/How-To%20Guides/meshing_tips.html).

## Whitewater pass

1. Approve the underlying splash first. Connect Whitewater to Simulation → Whitewater, then inspect Simulation → Particles and Scene → Liquid Particles. Check the whitewater cap in Resources. Compare Activity, Show and the simulation switches for spray, foam and bubbles.
2. Start with one source mechanism. Use field shading for **Wave Crest** on breaking edges or **Trapped Air** at plunging contacts. Inspect the highlighted areas and adjust the range until the intended regions qualify. Then raise emission rate in small increments. A high rate cannot fix an empty source mask.
3. If only a wake or impact should foam, add a Whitewater Source to Sources and localize with its shape mask. Check inversion, maximum depth, and any time gate. Watch particle count after changing cell size.
4. Shape the life cycle. Initial HP provides a starting budget. For a particle staying in one class with constant positive decay, HP divided by decay estimates seconds of life. Tune foam decay and drag for trails, spray buoyancy for hang time and bubble buoyancy for ascent. Check the bubbles-to-foam transition.
5. If foam floats above the surface, inspect Surface offset and initial spread. If spray ignores gravity, check Apply liquid forces and any separate force inputs. Check Apply liquid drains when whitewater outlives the main flow.
6. Compare visibility on the plate at full resolution. Separate apparent brightness and rendered size from particle count. Test Export Particles with the required groups. A surface Alembic alone cannot carry separate spray, foam and bubbles.

See the Whitewater, Whitewater Source and Export Particles sections of the [node reference](https://docs.jangafx.com/liquigen/pages/references/node_list.html).
