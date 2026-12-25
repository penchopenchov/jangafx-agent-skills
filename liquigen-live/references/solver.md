# Sources, motion and solver

## Build from the shot outward

Agree on units, scale, gravity direction, time of contact and required coverage. Match a measurable object before tuning liquid. A centimeter-wide stream and a waterfall need different voxel sizes, surface behavior and shot lengths. Start with enough resolution to keep the thinnest important stream several cells across and refine after motion approval.

LiquiGen moves particles using fields calculated on a sparse grid. Active regions follow liquid. A long-lived offscreen stream can consume resources even when the camera sees little. Check peak usage in Stats at the busiest frame. A smaller voxel resolves finer flow but increases active cells and particles. Halving cell width in a filled region can require roughly eight times the cells there. Surface mesh and whitewater have their own budgets.

## Wire the shot

| Purpose | Connection | Verify |
| --- | --- | --- |
| Liquid | Primitive or Import Geometry/Mask → Emitter Shapes → Simulation Emitters | Enabled on intended frames and source outside solid walls |
| Container or prop | Primitive or Import Geometry/Mask → Collider Shapes → Simulation Colliders | Active collision and correct inside/outside |
| Removal | Primitive → Drain → Simulation Drains | Position beyond visible action. Use a primitive for the drain, since imported models are unsupported here |
| Acceleration | Force → Simulation Forces | Inspect Constant force for gravity. Avoid accidentally doubling it |
| Secondary liquid | Whitewater → Simulation Whitewater | Check particle output through Scene too |
| Display on 1.0.3 | Simulation Particles → Scene Liquid Particles, Simulation Mesh → Scene Liquid Mesh | Particle and mesh visibility can be inspected separately |
| Image output | Camera, lights, ground and sky into Scene → Render → Export Image | Select camera on Export Image |
| Geometry output | Simulation Mesh or separate Meshing output → Export Mesh | Follow the surface branch used for the shot |

## Design the emission

1. **Footprint.** Select the shape feeding the source. Check dimensions, orientation, transform and clipping. A bigger emitting volume changes total generation even at constant rate density. For a nozzle, keep the source clear of the lip and small enough to fit inside the opening.
2. **Location and mode.** Volume fills the interior, Surface restricts generation near the shell. Fill replenishes gaps and is useful for smooth jets. Continuous Generation feeds at a selected rate even into a full region. Watch for unwanted pressure or spray. Use Fill with Just once where available to establish an initial pool. Inspect submersion and Reset previous liquid when returning flow is being accelerated again.
3. **Activity.** Check the gate and key track before changing the material. Use a one-step fill for a starting body and a separate emitter with a short keyed interval for the action. A deactivated source leaves previously emitted fluid in motion.
4. **Velocity.** Set Speed in m/s. Fixed direction defines orientation. Multiplying every component by the same positive number preserves direction. Towards Target aims the initial velocity, so gravity still bends the arc. Adjust Velocity transfer separately for a moving nozzle. Check where the centerline lands before changing breakup.
5. **Persistence.** Set particle lifetime globally on Simulation before expecting an emitter's Lifetime range to have an effect. Prefer a downstream drain when disappearance must occur in a specific place. Check inversion if the whole pool vanishes.
6. **Collision.** Check Collider activity and Show independently. For a bowl, use a thick, closed shell with an actual cavity. Inverting a solid shape changes which region is solid. A rendered Ground is a visual reference. Verify a physical floor via a connected collider.

## Tune flow in this order

- **Forces.** Establish gravity in a Constant node. Use another masked Constant for side acceleration, Drag to dissipate motion and Turbulence for local breakup. Inspect Line for directed flow or axial twist and Toroidal for a ring. Preview Mask Shapes, inversion and falloff. Compare on and off at the same step. A strong global disturbance can overwhelm the nozzle and erase contact detail.
- **Energy.** Increasing the PIC/FLIP percentage gives more FLIP behavior and retains more splash. Decrease it to damp chatter. Numerical damping alone cannot reproduce a viscous ribbon folding onto itself.
- **Thickness.** For genuine coiling enable Simulate viscosity and set Dynamic viscosity coefficient on the emitting source. Check density and stickiness. Increase viscosity solver iterations if convergence suffers. A smaller target error may improve folding at extra cost. Keep over-relaxation at the known working setting during diagnosis.
- **Cohesion.** Surface tension encourages rounded beads and connected strings. Test it independently from viscosity. Confirm displayed units when using physical values. The same coefficient can act differently with scale or density. Increase sub-steps on unstable high-tension or viscous shots.
- **Pressure.** In a closed test without sources, drains or lifetime loss, compare volume over time. If pressure reaches its iteration cap, increase the cap before tightening target divergence. Inspect compression compensation only after fixing leaks and checking actual particle loss versus mesh erosion.

## Stability check

Estimate travel per sub-step in voxels as `relative speed / (Step rate × Sub-steps × voxel size)`. For 0.65 m/s, 120 Hz, 4 sub-steps and 0.002 m cells the initial estimate is 0.68 cells. Acceleration, high-speed impacts and moving walls can exceed it. This is a diagnostic estimate, not a stability guarantee. If a narrow obstacle is crossed in one update, inspect the collider field, try more sub-steps and replay. Changing Step rate also affects timing and output mapping.

Consult JangaFX's [simulation overview](https://docs.jangafx.com/liquigen/pages/getting_started.html) and [node list](https://docs.jangafx.com/liquigen/pages/references/node_list.html) for the control names in the available release.
