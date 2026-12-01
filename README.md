<div align="center">

# fabric-skills for OpenCode

**Nine skills, three commands and a mixin reviewer for Minecraft Fabric modding.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Validate skills](https://github.com/vico93/fabric-skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/vico93/fabric-skills/actions/workflows/validate-skills.yml)
[![Build example mod](https://github.com/vico93/fabric-skills/actions/workflows/build-example.yml/badge.svg)](https://github.com/vico93/fabric-skills/actions/workflows/build-example.yml)
[![Secret scan](https://github.com/vico93/fabric-skills/actions/workflows/gitleaks.yml/badge.svg)](https://github.com/vico93/fabric-skills/actions/workflows/gitleaks.yml)
[![Minecraft](https://img.shields.io/badge/Minecraft-26.x%20%7C%201.21.x-62B47A)](#which-minecraft-versions)

</div>

AI coding agents write Fabric code from memory, and that memory is stale. Fabric changed more
in the last year than in the five before it: Minecraft 26.1 dropped obfuscation and Yarn, Loom
got a new plugin id, Fabric API renamed hundreds of classes, and 26.3 even swapped GLFW for SDL.
The result: mods that don't compile, mixins that silently do nothing, and HUDs that crash
dedicated servers.

This fork packages [fabric-skills](https://github.com/vvs1off/fabric-skills) for OpenCode V2.
It teaches the agent to detect which Minecraft version a project targets and verify APIs
against that version's sources.

## Install

OpenCode discovers the bundle when you open this checkout. To use it in **another Fabric mod
project**, copy [`.opencode/`](.opencode/) into the existing project root, alongside
`build.gradle`. Run one of these commands from this checkout:

**PowerShell**

```powershell
Copy-Item -LiteralPath '.\.opencode' -Destination 'D:\path\to\your-mod' -Recurse -Force
```

**macOS / Linux**

```sh
cp -R .opencode /path/to/your-mod/
```

If the project already has `.opencode/`, the copy merges the directories and replaces files
with matching names. The bundle is self-contained, including its MIT license; Python is only
needed for the repository's validator. Open the mod project in OpenCode. Definitions reload
on save, or you can use `/reload`.

## What's inside

### Skills (loaded automatically when relevant)

| Skill | What it teaches the agent |
|---|---|
| [`fabric-project-setup`](.opencode/skills/fabric-project-setup/SKILL.md) | `build.gradle`, `gradle.properties`, `fabric.mod.json`, entrypoints, mixin configs, client/common source split, and how to tell the **26.1+ unobfuscated era** from the **Yarn/remapping era** |
| [`fabric-mixins`](.opencode/skills/fabric-mixins/SKILL.md) | When *not* to write a mixin, `@Inject`, MixinExtras (`@WrapOperation`, `@ModifyExpressionValue`, `@Local`), accessors/invokers, class tweakers, cross-mod compatibility, `mixin.debug.export` |
| [`fabric-client-rendering`](.opencode/skills/fabric-client-rendering/SKILL.md) | HUD elements per version (`HudElementRegistry` vs older callbacks), `GuiGraphicsExtractor`/`GuiGraphics`/`DrawContext`, ARGB colours, tooltips, screens, zero-allocation render loops |
| [`fabric-networking`](.opencode/skills/fabric-networking/SKILL.md) | `CustomPacketPayload` + `StreamCodec`, payload registration on both sides, server-side validation checklist, `PlayerLookup`, `canSend` |
| [`fabric-config-and-keybinds`](.opencode/skills/fabric-config-and-keybinds/SKILL.md) | `KeyMappingHelper` / `KeyBindingHelper`, SDL vs GLFW key codes, dependency-free JSON config, YACL / Cloth Config, Mod Menu as a soft dependency |
| [`fabric-version-porting`](.opencode/skills/fabric-version-porting/SKILL.md) | A step-by-step porting process, Yarn -> Mojang migration, where to read changelogs, rename tables for Fabric API and vanilla |
| [`fabric-crash-debugging`](.opencode/skills/fabric-crash-debugging/SKILL.md) | Reading crash reports and `latest.log`, decoding Mixin errors, dependency resolution failures, client/server class-loading crashes, Gradle/Loom failures |
| [`fabric-release`](.opencode/skills/fabric-release/SKILL.md) | SemVer + Minecraft build metadata, changelogs, reproducible jars, publishing to Modrinth / CurseForge / GitHub from Actions with tokens only in Secrets |
| [`fabric-mcp-research`](.opencode/skills/fabric-mcp-research/SKILL.md) | Shared research workflow for MCModding-MCP (Fabric APIs, mappings, classes and examples) and Minecraft-Wiki-MCP (vanilla behavior), including evidence labels and missing snapshot/pre-release documentation fallback |

### Commands

| Command | What it does |
|---|---|
| [`/fabric/new [name]`](.opencode/commands/fabric/new.md) | Asks for project details, looks up current versions, scaffolds the mod and verifies the build |
| [`/fabric/port <version>`](.opencode/commands/fabric/port.md) | Inspects the mod, proposes a porting plan, ports it and verifies the build |
| [`/fabric/check [path]`](.opencode/commands/fabric/check.md) | Audits the current mod or the supplied path and reports prioritized findings and the build result |

`new` and `port` use Build in the current session. `check` runs Plan in a background session.
The audit does not edit source or configuration. Its Gradle build can write outputs and
caches or download dependencies; request a **zero-write audit** to skip it. A skipped or
denied build is reported as `NOT RUN`.

### Agent

| Agent | What it does |
|---|---|
| [`mixin-reviewer`](.opencode/agents/mixin-reviewer.md) | Reviews mixins for wrong targets, fragile injection points, conflicts with other mods (Sodium, Iris, Lithium...) and safer alternatives. Native edits are denied; shell commands require approval. |

### Example mod

[`examples/example-mod`](examples/example-mod) is a minimal client-side mod for the latest
stable Minecraft that follows every rule in the skills: a coordinates HUD element, a key that
toggles it, one MixinExtras mixin and a JSON config. CI builds it on every change.

## Before / after

**Prompt:** *"Add a HUD that shows my coordinates, toggled with H."* (project on Minecraft 26.3)

<table>
<tr><th>Without fabric-skills</th><th>With fabric-skills</th></tr>
<tr><td>

```java
// build.gradle: id 'fabric-loom', mappings yarn...
public class ExampleModClient implements ClientModInitializer {
  KeyBinding key = KeyBindingHelper.registerKeyBinding(
    new KeyBinding("key.examplemod.toggle",
      InputUtil.Type.KEYSYM, GLFW.GLFW_KEY_H,
      "category.examplemod"));

  public void onInitializeClient() {
    HudRenderCallback.EVENT.register((ctx, tick) -> {
      var p = MinecraftClient.getInstance().player;
      ctx.drawText(MinecraftClient.getInstance()
          .textRenderer, String.format("%d %d %d",
          p.getBlockX(), p.getBlockY(), p.getBlockZ()),
          4, 4, 0xFFFFFF, true);
    });
  }
}
```

</td><td>

```java
// build.gradle: id 'net.fabricmc.fabric-loom', no mappings
toggle = KeyMappingHelper.registerKeyMapping(new KeyMapping(
    "key.examplemod.toggle_hud",
    InputConstants.Type.KEYBOARD, InputConstants.KEY_H,
    KeyMapping.Category.register(ExampleMod.id("main"))));

HudElementRegistry.attachElementAfter(
    VanillaHudElements.HOTBAR, ExampleMod.id("coords"),
    CoordinatesHud::extract);

// CoordinatesHud.extract(GuiGraphicsExtractor g, DeltaTracker d):
if (!cfg.hudEnabled || mc.player == null
        || mc.gui.hud.isHidden()) return;
g.text(mc.font, cachedText, x, y, 0xFFFFFFFF, true);
// cachedText is rebuilt in END_CLIENT_TICK only when
// the block position changes: no per-frame allocation
```

</td></tr>
<tr><td>

- Yarn names and a `mappings` line on an unobfuscated version: **does not compile**
- `KEYSYM` and `GLFW` no longer exist on 26.3
- Deprecated HUD callback
- `0xFFFFFF` is fully transparent since 1.21.6, so the text is **invisible**
- NPE on the title screen, `String.format` every frame, ignores F1

</td><td>

- Right Loom plugin and APIs for the detected version
- ARGB colour, null-safe, respects F1
- Allocation-free render path
- Translation keys instead of hardcoded strings
- Builds on the first try

</td></tr>
</table>

## Example prompts

```text
Create a client-only Fabric mod that shows a compass bar at the top of the screen.
```
```text
/fabric/new Better Pings
```
```text
/fabric/port 26.3
```
```text
My dedicated server crashes on startup with "Cannot load class net.minecraft.client.Minecraft
in environment type SERVER". Here's the log: ...
```
```text
Add a packet so that pressing G pings the block I'm looking at for nearby players.
Validate everything on the server.
```
```text
Use the mixin-reviewer subagent to review my mixins for compatibility with Sodium and Lithium.
```
```text
/fabric/check
```
```text
Set up a GitHub Actions release that publishes to Modrinth when I push a tag.
```

## Which Minecraft versions?

The shared `fabric-mcp-research` skill guides the agent to use the connected MCModding-MCP and Minecraft-Wiki-MCP servers for version-aware research, while checking actual project sources before treating an API as verified.

The skills **never hardcode version numbers** for you to copy. They tell the agent to look up
the current Minecraft, Fabric Loader, Loom and Fabric API versions on
[fabricmc.net/develop](https://fabricmc.net/develop/) and
[meta.fabricmc.net](https://meta.fabricmc.net/), and to verify names in the decompiled sources
of *your* version.

They cover both eras explicitly:

- **Minecraft 26.1 and newer**: unobfuscated, Mojang names, `net.fabricmc.fabric-loom`, no
  mappings (examples verified against 26.3).
- **Minecraft 1.20.x - 1.21.11**: remapping Loom with Yarn or Mojang mappings, with the
  differences called out wherever an API changed.

## How it works

Each skill is a Markdown file with a `description` that tells OpenCode *when* to load it. When
you ask about a HUD, a crash, a packet or a port, OpenCode can load the matching skill and
follows it: detect the project's era, look up current versions, check names in generated
sources, write the code, and avoid the listed common mistakes. The commands chain those skills
into complete workflows, and the agent provides an independent second opinion on mixins.

## Roadmap

- [ ] NeoForge support (skills + detection of multi-loader projects)
- [ ] Architectury / multi-loader setups
- [ ] Meteor Client addon skill
- [ ] More skills: data generation, blocks & block entities, entities, world rendering,
      game tests, commands
- [ ] Multi-version projects (Stonecutter)
- [ ] Evals that check the agent's output compiles against real versions
- [ ] A recorded demo GIF

Ideas and requests are welcome in [issues](https://github.com/vico93/fabric-skills/issues).

## Contributing

Contributions are very welcome, especially corrections when Fabric or Minecraft changes an
API. Read [CONTRIBUTING.md](CONTRIBUTING.md) for the skill format, how to verify code against
real sources, and how to run the checks locally. Security issues: see [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE). Not affiliated with Mojang, Microsoft, FabricMC or OpenCode. Minecraft is a
trademark of Mojang Synergies AB.
