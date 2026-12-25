# Agent skills for EmberGen and LiquiGen

Direct fire, smoke and liquid simulations with an AI agent while you watch the shot in the application. These unofficial skills teach a desktop agent how to inspect the node graph, adjust one setting at a time and replay the same moment for comparison.

| Skill | What you can work on | Blender helpers |
| --- | --- | --- |
| [EmberGen Live](embergen-live/SKILL.md) | Explosions, fire, smoke, dust and particles | [Export an FBX stage](embergen-live/references/transfer.md) and check OpenVDB caches |
| [LiquiGen Live](liquigen-live/SKILL.md) | Pouring, splashes, viscous fluids, whitewater and meshing | [Transfer cameras and colliders](liquigen-live/references/transfer.md) and check Alembic meshes |

## Get started

You need the relevant JangaFX application and an agent that can see and operate your desktop. Blender is optional. The skills use the visible application controls and require no dedicated MCP server.

1. [Download the ZIP](https://github.com/penchopenchov/jangafx-agent-skills/archive/refs/heads/main.zip) and extract it, or clone this repository.
2. Copy the entire `embergen-live` or `liquigen-live` folder into your agent's skills directory. For Codex, use `~/.codex/skills/`. Restart or refresh the agent's skill list.
3. Open a working copy of your scene. Ask the agent to use the skill and describe the change you want to see.

For an agent without automatic skill discovery, give it the repository URL and ask it to read the relevant `SKILL.md` and linked guides. Follow the host's desktop control and permission rules.

## Try a first pass

**EmberGen**

> Use $embergen-live. Keep the blast timing and camera fixed. Show me the current explosion, then make the smoke linger longer. Replay both from the same starting frame and tell me which setting changed.

**LiquiGen**

> Use $liquigen-live. Make the stream land closer to the spout. Keep the nozzle angle fixed, adjust the speed, then reset and replay so I can compare the landing point.

## Compatibility

The desktop guides include observations from EmberGen 1.1.0 and LiquiGen 1.0.3 on Windows. Check control names and node connections against your installed version. The [EmberGen checks](embergen-live/references/checks.md) and [LiquiGen checks](liquigen-live/references/checks.md) describe what was tested and how to build a practice stage. Application binaries, project files and simulation caches are excluded.

This is an independent community project unaffiliated with JangaFX.
