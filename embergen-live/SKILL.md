---
name: embergen-live
description: Operate EmberGen through visible desktop controls for live VFX direction, node graphs, fire, explosions, smoke, dust, particles, keyframes, looping effects, performance troubleshooting, Blender scene and camera transfers, OpenVDB caches, EXR passes and flipbooks. Use when asked to work in EmberGen, troubleshoot a shot or hand a simulation between applications.
---

# EmberGen Live

Work in the open EmberGen window so the artist sees each change. Use the host's native computer-use tools and follow its focus, permission and interruption rules. The live workflow needs window observation, mouse actions, keyboard input and fresh screenshots. No bridge, network service or file reload is required. If desktop control is unavailable, give exact UI steps and identify what remains unobserved.

## Start here

1. Read the project label **inside EmberGen**, Edited state, selected node, camera, Scene/Render/Export tab, playback, frame, loop mode and Autokey. Inspect the visible controls before sending input. Respect concurrent user input. On interruption, stop driving and reobserve before resuming.
2. Preserve the current session. Work in place for requested live tweaks. Before replacing a scene or restructuring a graph, protect edits in a new take with Save As as appropriate. Never silently discard edits. Keep outputs separate from previous takes. Do not load a sample over a working shot.
3. Translate direction into one visible target. Identify the node, tab, parameter, units, starting value and driver. Trace the actual wires. Select only the intended node. Star frequently used controls in Node Details for Favorites beside Scene.
4. Establish a reference from the shot camera. For a transient, choose the loop dropdown → Simulation → Repeat and a reset frame past the tail, if appropriate. Record prior playback settings. Timeline Loop alone can replay keys over older smoke.
5. Make a small reversible edit. On 1.1.0, click the number once, check selected digits, send individual keys, then click blank header space to commit. Read back the displayed value and units. If a control is animated or driven, edit its source deliberately.
6. Check the effect at the same phase and framing. Replay physics from a known start. Evaluate shading on a paused volume. A moved playhead cannot establish a rebuilt simulation. Keep the viewport visible and allow direction between passes.
7. Report the actual change, observed result and any uncertainty. Preserve the requested live loop or pause after a standalone test. Distinguish in-memory edits, saved takes and validated outputs. For handoff, record the camera, timing, seed, affected controls and file paths.

## Choose the relevant guide

| Work | Read |
| --- | --- |
| First contact, selecting, wiring, searching, entering values, shortcuts, recovery | [Desktop operation](references/desktop.md) |
| Sources, domains, collisions, forces, resolution, particles and solver tuning | [Simulation and graph](references/simulation.md) |
| Timing, single bursts, animation, loops, drivers and variations | [Time and animation](references/time.md) |
| Translate art direction into testable changes | [Look development recipes](references/recipes.md) |
| Shading, lighting, render passes, EXR, compositing and game textures | [Rendering](references/render.md) |
| Blender → FBX/ABC → EmberGen → VDB → Blender | [Shot transfer](references/transfer.md) |
| Troubleshooting, skill checks and the optional local example | [Verification playbook](references/checks.md) |

Use the installed app as the authority on available labels, shortcuts and units. The desktop observations and local example are from Windows EmberGen 1.1.0. The linked JangaFX manuals are updated independently. Recipes are starting hypotheses. Verify them against the shot.

## Pick the right kind of edit

| Direction | First place to work | Check |
| --- | --- | --- |
| Move the origin, change the initial silhouette | Connected shape and emitter transform | First active frames and contact |
| Make it travel farther or hang longer | Emitter, forces, Simulation | Fresh playback through the tail |
| Change when something happens | Activity, override, keys, time mapping | Event frame and a later landmark |
| Change the exported voxel values without changing motion | Volume Processing | Paused preview and a sample grid |
| Change brightness, color, light or contrast | Shading, lights, Scene | Same paused frame and Render pass |
| Match a plate or Blender camera | Import, Camera, Render | Overlay and two distant frames |

The [Blender exporter](scripts/to_ember.py) and [VDB checker](scripts/check_vdb.py) are optional offline handoff tools. They do not drive EmberGen. Resolve paths relative to this skill folder. For a desktop-only harness, use the manual alternatives in the transfer guide.
