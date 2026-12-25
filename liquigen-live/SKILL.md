---
name: liquigen-live
description: Operate JangaFX LiquiGen through visible desktop controls for liquid simulation, pouring, splashes, viscous fluids, whitewater, meshing, shot timing, rendering, debugging and Blender camera, collider or Alembic transfers. Use for live LiquiGen direction and .liquigen projects.
---

# LiquiGen Live

Keep the artist's simulation on screen. Use the host's computer-use tool for visible gestures, observations and verification. The two optional Blender helpers are for transferring assets and checking output. They do not control LiquiGen. If the desktop is inaccessible, explain which operations remain unobserved and provide the corresponding manual steps.

## Operating loop

1. Check the version, foreground window, internal project title and Edited state. Check whether Home is covering an existing project. Return to Project preserves it. Inspect playback, frame, camera, selected node, drivers, Recording and Autokey. Stop on user interruption and refresh after any user input.
2. Preserve work. Use the open scene for requested live adjustments. Before experiments on an existing shot use Save As into a fresh take and verify its links and export paths. Never silently discard unsaved changes. Do not load a demo over the active shot.
3. Translate the note into one observable change. Record the control, unit, old value and driver. Star the most useful controls in Node Details and open Favorites beside Scene. Keep framing and other controls fixed.
4. Change one influence at a time. In the tested Windows build pause, click selected digits, type a value and click blank header space to commit. Verify the formatted value, correct node and units. If an action only hovered, inspect before retrying.
5. Replay changes to emission, forces, colliders and solver from a known start. Use the Simulation node's **Reset Simulation** and **Reset Time** for repeated live reviews. Check the reset actually clears the previous fluid. Pause for material comparisons. For mesh edits check the new surface both stationary and across moving frames.
6. Compare onset, contact, maximum spread and tail at the same simulated times. Give the artist room to steer. State what changed, what was visible and whether the change is in memory, saved or exported. Leave a requested loop running, otherwise pause after a test.

## Choose the control and guide

| Need | Start here |
| --- | --- |
| Operate the app, pick a preset, enter values, navigate or wire pins | [Desktop and graph](references/desktop.md) |
| Aim the stream, change flow, contain liquid, make syrup coil, control forces | [Sources and solver](references/solver.md) |
| Fix leaks, missing liquid, rough surfaces, whitewater or resource errors | [Diagnostics, meshing and whitewater](references/surface.md) |
| Time an impact, replay a take, key a nozzle, use drivers, match fps | [Time and animation](references/time.md) |
| Turn direction into specific experiments for a pour, splash, wake or waterfall | [Art direction](references/recipes.md) |
| Light water, adjust absorption, render EXR passes, flipbooks or engine assets | [Rendering and delivery](references/render.md) |
| Bring in Blender cameras and proxies, export ABC, check timing and velocity | [Blender workflow](references/transfer.md) |
| Test competence, reproduce the local demo or hand off to another artist | [Verification](references/checks.md) |

## Version check

On Windows **1.0.3**, Simulation contains **Mesh** and **Liquid Appearance** tabs. The Simulation **Mesh** output feeds Scene → Liquid Mesh and Export Mesh directly. Export Image has its own camera selector. Newer documentation describes a separate Meshing node and additional export conventions. Inspect pins, menus, labels and tooltips before following version-specific instructions. The local demo used **120 Hz**. Read Step rate in each project.

Separate particle motion, reconstructed mesh and shading. Check the particles first if the silhouette is wrong. If particles are correct, inspect the mesh. If geometry reads well, light and shade it. A mesh cache carries geometry and enabled attributes. Deliver an image pass or rebuild the material in the receiving renderer for the final look.

Optional tools are [Blender FBX export](scripts/to_liquigen.py) and [Alembic mesh verification](scripts/check_mesh.py). Resolve paths from this folder. No external service is needed.
