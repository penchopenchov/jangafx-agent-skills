# Simulation and graph

## Map the existing shot

Start with an existing working graph or the default preset in a new take. Follow labeled sockets on screen. These are dependency paths, and intermediate labels can vary by version.

| Role | Route |
| --- | --- |
| Volume source | Shape Primitive or Import Geometry / Mask → Emitter Volume, Shapes → Simulation, Emitters |
| Obstruction | Shape or Import Geometry / Mask → Collider, Shapes → Simulation, Colliders |
| Flow control | Force node → Simulation, Forces. Feed a shape into the force mask to localize it |
| Particle layer | Shape → Emitter Particles → Simulation, Emitters. Also wire Simulation, Particles → Scene, Particles for rendering |
| Look | Follow the Simulation and Volume Processing branch into the scene's shading and lighting setup. Check Scene and Camera connections to Render |
| Cache | Volume Processing, VDB → Export VDB. Import Transform is optional |

Trace from the target output to determine which branch matters. Rename source roles on a new graph, for example core, dust, set, overhead drift. A single connected shape can affect multiple consumers. Check downstream wires before moving it.

## Set scale before detail

1. Identify a known dimension in the set. Decide which parts of the action must fit, including expansion, travel and the tail outside camera. Turn on domain bounds. Confirm that sources overlap the interior and are clear of solid proxies.
2. Per-axis physical extent = voxel count × voxel size. A 256³ grid at 0.1 m spans 25.6 m each way. At centered X/Y and minimum Z that spans ±12.8 m horizontally and 0–25.6 m vertically. Zero position determines which edge moves when changing a count.
3. To keep that extent at 128³ use 0.2 m cells. Doubling counts on all axes gives eight times the cells. A finer cell size alone shrinks coverage. Allocate extra cells along motion first. Watch GPU memory and step time before increasing upscaling or particle counts. Upscaling also costs memory.
4. Start coarse enough for interaction. Keep important emitters, gaps and proxy thickness several cells wide as a practical test. Recheck contact and timing at delivery resolution. A high-quality viewport cannot restore flow the solver never resolved.

## Build the source

- **Combustion** supports heated, burning effects. **Colored Smoke** is a density and color workflow. It has no temperature field. A missing Combustion tab can be a mode choice. Avoid changing mode on an established take without preserving its settings.
- A primitive defines the injection footprint. Change its size for width and silhouette. Move the emitter root when all its child shapes should move together. Check imported parent controls, axis inheritance and offsets before correcting position twice.
- Check Activity before raising any rate. Inspect each channel's emission method. Disabled channels contribute nothing. Add accumulates over time, a cap can limit accumulation, and Replace can stamp a distinct shape each step. Soften an obvious stamp with the emission gradient or change the source shape.
- Distinguish direct Smoke emission from Generated smoke in Simulation → Combustion. Temporarily isolate each contribution to identify the persistent source. In simple mode inspect Flame intensity and Expansion separately. Keep advanced settings intact when the shot already relies on them.
- For movement from a translating source, inspect velocity transfer. For a wider initial push, inspect emitter Pressure and Simulation Expansion separately. Hold seed and activity constant while comparing. Excess pressure randomization can weaken the coherent push.

### Shape choices beyond a single primitive

- To break a spherical silhouette, combine offset shapes with Shape Blend. Try Smooth Union to join lobes, or subtract B from A to carve an opening. Inspect the result before emission. A Shape Transform can move multiple inputs together.
- For a clustered burst, connect Shape Burst to Emitter Volume's Shapes input. Begin with a few shapes and a fixed seed. Use Single Burst with a Trigger key changing from false to true on cue. Adjust distribution in Positions and growth duration in Shapes or Main as available. Inspect the emitter gate as well. A trigger outside the active emission window can produce nothing.
- Shape Particles supplies a moving footprint to other nodes. Emitter Particles creates the simulated particle layer. Choose by the desired output. For a rapidly moving sphere primitive, inspect Fill motion gaps before compensating with higher emission.
- To follow an imported part, enable its entry in Import → Control. Enable Import control on the target's Transform tab, connect the new control pins and verify inheritance one axis at a time. Simulation exposes this option under Domain for moving bounds. Check that a moving domain leaves room for the trailing smoke.

## Direct the flow

| Desired motion | Control and test |
| --- | --- |
| Faster rise | Inspect temperature and buoyancy. Balance against Smoke weight. Compare height at a fixed time |
| Lateral travel | Start with Simulation Wind direction and speed, little chaos. Confirm axis in top view |
| Local push or pull | Use a Point force with falloff. Check direction and mask at two distances |
| Stream or spiral | Line force push along its axis, twist around it, repel away from it. Check orientation before strength |
| Rolling ring | Inspect a Toroidal force's orientation, radius and influence in side view |
| Break up uniform motion | Noise force at a visible scale. Limit it to selected regions with a mask. Check Show Force Mask, tethering and channel weights |
| Large curls vs busy edges | Tune Large vorticity for broad rolling forms, then small-scale Vorticity intensity. Check masks and reduce high-frequency noise if the image boils |
| Thin wisps disappear too soon | Inspect smoke dissipation. Multiplicative loss fades proportionally. Subtractive loss removes low values quickly. At 50% multiplicative loss per second, a parcel without new input retains about 25% after two seconds |
| Soft or noisy transport | Compare Linear and Cubic advection on the same interval. Cubic may retain more detail at higher cost. On ringing or speckles, reduce fine injection and vorticity, then check accuracy |

## Make collisions intentional

- Verify Collider activity, collision enable/ignore flags and mode for Volume, Particles or both. A visible proxy alone proves only placement. A moving shape may still transfer velocity when collision response is disabled. Isolate velocity transfer when diagnosing a wake.
- Check solid ground, ceiling and each domain wall independently of the rendered ground. A hard flat cut near the boundary suggests insufficient extent. A sheet spreading along the edge suggests a solid boundary.
- Test a broad low-speed smoke source against a simple wall. Compare disabled and enabled from reset. Inspect side-on at contact. Fix open meshes, thin surfaces, scale or frame sampling before raising Projection quality. Distance repulse can widen a contact gap. Friction affects sliding.
- Projection affects pressure and contact. Compare stable vs fast presets at the same step. For rapidly changing bursts, test with Reuse Projection Solution off. Increase near-surface iterations only after validating the obstacle shape.

## Particles

Begin with modest emission and a short lifetime. Check whether the layer spawns at a point, within a shape or on its surface. Isolate spawn masks, initial direction, speed spread and life before shading. In Active Forces, high Volume influence entrains particles in the fluid. Low influence exposes independent gravity, damping and other forces. Verify both the particle collision settings and the collider's target mode.

For sparks, begin with emissive rendering and injection disabled. Test motion, then size and fade over life against dark and bright backgrounds. Light injection changes smoke illumination. Velocity/component injection feeds back into the fluid and requires a fresh pass. Watch Simulation → Particles limits for cutoffs. Use Render's particle visibility for a separate layer or the particle export node for Alembic if supported. VDB grids alone do not preserve individual sprites.

For control definitions see the [JangaFX node reference](https://docs.jangafx.com/embergen/pages/references/node_list.html). Match the section to the selected node and subtype before applying a setting.
