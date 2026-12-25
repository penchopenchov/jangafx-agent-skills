# Desktop operation

## Read the surface

Use an app-scoped screenshot for EmberGen. Read the menu strip, project name, Edited marker and active tab. With custom-drawn widgets, the accessibility tree can be almost empty. Work from the current frame. Never reuse coordinates across resizes, popups or layout switches. Verify the active target again after a file picker, hover menu or user action.

- **Scene** is the working view. Check its camera dropdown, View filters, quality and overlays. Keep the artist's shot framing. Use a separate inspection camera for orbiting when necessary. Check the camera navigation preset before assuming mouse bindings. The orientation gizmo is useful for side/top checks.
- **Render** previews a specific render setup and pass. Read its node and camera wiring. **Export** can show previously generated material even while the live simulation changes.
- **Node Graph** defines dependencies. **Node Details** shows the selection. Several selected nodes of the same type can edit together. **Favorites** exposes starred parameters across nodes. Check which duplicate label belongs to which node.
- **Timeline** holds keys, loop boundaries and output ranges. Inspect the simulation indicator as well as the playhead. Switch between seconds and frame units before entering timing values.

## Find and edit reliably

1. Click a node body away from pins and its power toggle. Read the resulting Details heading. Try Ctrl+P and a distinctive word such as `buoyancy` to find a parameter. Check the owning node, especially when there are several emitters. Use Ctrl+Enter for commands. Dismiss a palette before issuing other shortcuts.
2. Read the current value, suffix, slider range and override icon. A star adds a Favorite. The circular override control changes the driver. Do not confuse those two. Scroll the intended panel and confirm the heading after scrolling.
3. For a relative change drag a short horizontal distance and release. For an exact value select the numeric text, check highlight, type the number with individual keys and read it before committing. On the tested machine bulk paste could silently fail. A blank part of the Favorites heading committed a selected field when Enter did not. Watch for clamping, unit conversion, rounding or a key immediately replacing the edit.
4. Move off the control so tooltips clear. Capture the displayed value and viewport. On a missed click, check for a hover-only response, occlusion, a modal, text focus or a changed layout. Do not double-click to compensate. Only retry the missing action.
5. To reverse, restore the captured value or original driver and replay if needed. Use Undo only with a known last edit and no intervening user change. Restoring a slider does not rewind fluid history.

## Build or repair the graph

- Center the graph, zoom near the target and use the minimap for distant branches. Expand a pane with its corner icon if labels are unreadable. A floating viewport can hide pins. Restore the working split afterward.
- Trace from the desired output upstream before adding anything. Preserve the existing Simulation and downstream pipeline. Check dimmed or disabled nodes and branch-specific settings.
- Right-click empty graph space, type part of the node name, and pick the intended subtype. Alternatively drag a pin to **empty** graph space to get compatible choices with automatic connection. Check the new node and its wire.
- To connect existing nodes, hover the source pin until identified, drag to the center of the compatible destination pin and release. Inspect both endpoints. If a creation menu appears, dismiss it, enlarge the view, and reconnect. Check whether the destination accepts several wires or has replaced a prior input. Avoid bulk autolinking in an established graph.
- To isolate a cause, record a node's current enabled state, toggle it temporarily, replay if upstream of the solver and restore it after the comparison. Leave unrelated branches intact.

## Local shortcut card

Bindings below come from the tested 1.1.0 installation. Check tooltips or Settings → Preferences → Shortcuts for differences. Give focus to the intended panel and leave text entry before shortcuts.

| Task | Keys |
| --- | --- |
| Play or pause, step once, reset, hard reset | Space, Z, R, Ctrl+R |
| Timeline loop, sync, Autokey, frame units | L, D, A, Shift+F |
| Previous or next key, curve editor | Left or Right, backtick |
| Maximize under pointer, or Scene / Graph / Timeline / Details | Ctrl+Space, Alt+1 / 2 / 3 / 4 |
| Center graph, center selection, reset graph zoom | Ctrl+Shift+G, Ctrl+Shift+H, Shift+0 |
| Previous node, upstream or downstream selection | Tab, Ctrl+U, Ctrl+Shift+U |
| Move, rotate, scale manipulator | Q, W, E |
| Show bounds, shapes, simulation, stats, backplate | B, H, M, Shift+S, Shift+B |
| View quality low through high | Ctrl+1 / 2 / 3 |
| Import asset, Save As, increment and save | Ctrl+Shift+I, Ctrl+Shift+S, Alt+Shift+S |

## Files and recovery

File → Open Project loads an .ember scene. File → Import adds an asset. For a swap, use the intended Import node's Asset picker. A Windows picker may be a separate owned window. Verify its title and visible **File name** field before typing. The accessibility label once indicated Search despite the apparent focus. Check the text in the correct box and the resulting asset or in-app project label. Cancel a misdirected picker. On overwrite prompts, choose a fresh name unless replacement was intended.

Save As can change project-relative paths. Verify linked assets and all export destinations afterward. Use the target node's Export Now for a single output. File → Export can launch multiple jobs.

See JangaFX's [interface](https://docs.jangafx.com/embergen/pages/references/ui_reference.html), [palettes](https://docs.jangafx.com/embergen/pages/references/How-To%20Guides/palettes.html), [preferences](https://docs.jangafx.com/embergen/pages/references/settings.html) and [getting started guide](https://docs.jangafx.com/embergen/pages/getting_started.html).
