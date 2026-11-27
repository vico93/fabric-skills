# Ornithe skills for OpenCode

[![Validate skills](https://github.com/vico93/fabric-skills/actions/workflows/validate-skills.yml/badge.svg?branch=ornithe)](https://github.com/vico93/fabric-skills/actions/workflows/validate-skills.yml?query=branch%3Aornithe)
[![Build example mod](https://github.com/vico93/fabric-skills/actions/workflows/build-example.yml/badge.svg?branch=ornithe)](https://github.com/vico93/fabric-skills/actions/workflows/build-example.yml?query=branch%3Aornithe)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Eight skills, three commands and a mixin reviewer for modding historical Minecraft: Java Edition with [Ornithe](https://ornithemc.net/). This branch adapts the [OpenCode Fabric bundle](https://github.com/vico93/fabric-skills/tree/main), originally [fabric-skills for Claude Code](https://github.com/vvs1off/fabric-skills).

The supported Minecraft targets are the [listed Ornithe game IDs](.opencode/skills/ornithe-project-setup/references/minecraft-versions.txt), from Classic **`c0.0.12a_03-200018`** through release **`1.14.4`**, inclusive. Setup and porting ask for an exact ID and prompt again if it isn't listed. If you explicitly request `latest`, it means **`1.14.4`**; omitting the version leaves the choice to you.

The workflows then check the loader, Calamus generation, game side and available modules for that ID. For example, Beta `b1.7.3` has separate client/server Feather builds on Gen 1 and shared mappings on Gen 2.

## Install

Use the **`ornithe` branch**. Open this checkout in OpenCode V2 to use the bundle here. To use it in another mod project, copy [`.opencode/`](.opencode/) alongside that project's Gradle build. From this checkout:

```powershell
# PowerShell: use the path to your existing mod directory
Copy-Item -LiteralPath '.\.opencode' -Destination 'D:\path\to\your-mod' -Recurse -Force
```

```sh
# macOS / Linux
cp -R .opencode /path/to/your-mod/
```

This merges directories and replaces files of the same name. The skills, commands and reviewer have Ornithe-specific names, so they can be installed alongside the modern Fabric bundle. The directory includes its MIT license and works without Python, a Claude plugin, or a project config file. OpenCode discovers changes on save; use `/reload` to refresh manually.

## Commands

| Command | What it does |
|---|---|
| [`/ornithe/new [mod name]`](.opencode/commands/ornithe/new.md) | Resolve a historical target and its libraries, scaffold from the appropriate official template, build and inspect the remapped jar(s). |
| [`/ornithe/port <game ID>`](.opencode/commands/ornithe/port.md) | Compare source and destination mappings, sides and features, then port and verify. Example: `/ornithe/port b1.7.3`. |
| [`/ornithe/check [path]`](.opencode/commands/ornithe/check.md) | Audit the existing project and report prioritized findings. Try `/ornithe/check examples/example-mod` from this checkout. |

`new` and `port` run in the current Build session. `check` uses Plan in a background session; it does not edit source or configuration. A Gradle build writes outputs/caches and may download dependencies. Request a **zero-write audit** to skip it (`Build: NOT RUN`). For a focused review, ask OpenCode to use [`ornithe-mixin-reviewer`](.opencode/agents/ornithe-mixin-reviewer.md); native edits are denied and shell commands require approval.

## Skills

| Skill | Use it for |
|---|---|
| [`ornithe-project-setup`](.opencode/skills/ornithe-project-setup/SKILL.md) | Exact archive IDs, remapping Loom + Ploceus, Feather/Calamus, Gen 1 split vs Gen 2 setups, optional patches, OSL entrypoints and Quilt/Fabric metadata. |
| [`ornithe-mixins`](.opencode/skills/ornithe-mixins/SKILL.md) | Finding and verifying a Feather owner/descriptor on the correct side; choosing an event, accessor or injector; checking production remapping. |
| [`ornithe-client-rendering`](.opencode/skills/ornithe-client-rendering/SKILL.md) | Drawing a HUD, screen, tooltip or world overlay using the client's actual GUI and render path. |
| [`ornithe-networking`](.opencode/skills/ornithe-networking/SKILL.md) | Verifying a multiplayer transport, registering OSL channels, validating requests and respecting the game thread. |
| [`ornithe-config-and-keybinds`](.opencode/skills/ornithe-config-and-keybinds/SKILL.md) | OSL key registration, edge-triggered input, historical translation files, persistent settings and optional config libraries. |
| [`ornithe-version-porting`](.opencode/skills/ornithe-version-porting/SKILL.md) | Backports and forward ports, mapping generation changes, missing features, and comparing source behaviour. |
| [`ornithe-crash-debugging`](.opencode/skills/ornithe-crash-debugging/SKILL.md) | Separating Gradle, loader, OSL, mixin, wrong-side, wrong-generation and native failures. |
| [`ornithe-release`](.opencode/skills/ornithe-release/SKILL.md) | Remapped distribution jars, sided artifacts, honest archive/loader labels, and release automation. |

## Example mod

[`examples/example-mod/`](examples/example-mod/) is a client-only coordinates HUD for **Minecraft 1.7.2, Fabric Loader, Calamus Gen 2**. It uses OSL's `client-init`, Keybinds and Lifecycle Events, one mixin into Feather's `GameGui#render(FZII)V`, and `en_US.lang` translations. Press **H** to toggle it; the setting is saved in `config/examplemod.json` under the game directory.

From `examples/example-mod/`, run `./gradlew build` (PowerShell: `.\gradlew.bat build`). Use `runClient` to try the HUD. The build uses the checked-in wrapper and a modern JDK (CI uses JDK 25); the mod compiles to Java 8 bytecode. The runtime jar is in `build/libs/`, alongside a separate sources jar. This example pins one target; the skills look up versions for new projects.

## Where the skills look things up

- [Develop](https://ornithemc.net/develop/), [Ornithe Meta](https://meta.ornithemc.net/) and the [mod template branches](https://github.com/OrnitheMC/ornithe-mod-template/branches): versions, game sides, dependencies, build layout and loader metadata.
- [Ploceus](https://github.com/OrnitheMC/ploceus), [Calamus](https://github.com/OrnitheMC/calamus) and [Feather](https://github.com/OrnitheMC/feather): Loom integration, intermediate IDs and readable names. [Feather Diff](https://ornithemc.net/featherDiff) compares mappings.
- [Ornithe Standard Libraries](https://github.com/OrnitheMC/ornithe-standard-libraries) and [Ornithe Extended Libraries](https://github.com/OrnitheMC/ornithe-extended-libraries): module sources and per-game coverage; `oxl` is the extended libraries' mod ID.
- [Sparrow and Raven](https://github.com/OrnitheMC/sparrow-and-raven) describe signature and exception patches. [Keratin](https://github.com/OrnitheMC/keratin) builds mappings; [GitCraft](https://github.com/OrnitheMC/gitcraft) can generate a private local source history for comparison. Neither is a runtime dependency of the example.

See [CONTRIBUTING.md](CONTRIBUTING.md) for verification and `python scripts/validate_skills.py`. [MIT license](LICENSE). Not affiliated with Mojang, Microsoft, OrnitheMC, FabricMC, QuiltMC or OpenCode.
