# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this
project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Shared `fabric-mcp-research` skill integrating MCModding-MCP for Fabric/API research and Minecraft-Wiki-MCP for vanilla behavior, with evidence labels and a fallback workflow for snapshots and pre-releases.
- MCP research guidance in all topic skills, `/fabric` commands and contributor documentation.
- Minecraft 26.4 notes taken from Fabric's release post and marked DOCUMENTED until checked against sources: a "26.3 -> 26.4" section in `fabric-version-porting` (removed Fabric APIs, client registries, runtime-only command crashes, fluids, block sounds, dispensers), a "Registering renderers and screens" section and the one-argument `extractRenderState` / `GuiPipeline` changes in `fabric-client-rendering`, and key mapping contexts in `fabric-config-and-keybinds`.

### Changed

- `fabric-mcp-research` now warns that the MCModding-MCP index can also trail a just-released stable version and points to `get_minecraft_version` to check which versions it contains.
- This fork ships its eight Fabric skills and `mixin-reviewer` directly in `.opencode/`.
  Copy that directory into a mod project to install. The workflows are now OpenCode
  commands: `/fabric/new`, `/fabric/port` and `/fabric/check`.

## [0.1.0] - 2026-11-01

### Added

- Claude Code plugin manifest and a self-hosted marketplace
  (`/plugin marketplace add vvs1off/fabric-skills`).
- Eight topic skills: `fabric-project-setup`, `fabric-mixins`, `fabric-client-rendering`,
  `fabric-networking`, `fabric-config-and-keybinds`, `fabric-version-porting`,
  `fabric-crash-debugging` and `fabric-release`. Each covers both the Minecraft 26.1+
  (unobfuscated, Mojang names) era and the older Yarn/remapping era, and ends with a
  "Common mistakes" section.
- Slash commands `/fabric-skills:new`, `/fabric-skills:port` and `/fabric-skills:check`.
- `mixin-reviewer` subagent.
- Example client-side mod for Minecraft 26.3 with a HUD element, key mapping, MixinExtras
  mixin and JSON config.
- CI: example mod build, skill validation and gitleaks secret scanning; local pre-commit hook.

[Unreleased]: https://github.com/vico93/fabric-skills/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/vvs1off/fabric-skills/releases/tag/v0.1.0
