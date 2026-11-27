---
name: ornithe-version-porting
description: Port or backport an Ornithe mod across historical Minecraft releases, snapshots, client/server archives or Calamus generations. Use when changing Feather, moving from a different mapping ecosystem, or deciding how to replace unavailable OSL APIs.
---

# Port an Ornithe mod

## Establish two baselines

First load `ornithe-project-setup` and follow **Select a supported Minecraft target** for the **destination**. Ask if none was given; only explicit `latest` means `1.14.4`. For an unlisted ID, warn and wait for a valid replacement before building or planning. The source of a backport can be outside Ornithe's supported range.

Record these separately for **source** and **destination**: exact game ID (including suffix), loader, available game sides vs mod sides, Calamus generation/Feather build, Loom/Ploceus pair, Java target, OSL/OXL modules and third-party dependencies, as applicable. Build the source before changing it; record pre-existing failures and user changes. Keep local work intact. Ask before changing the scope of a port (for example, dropping server support).

Use [Develop](https://ornithemc.net/develop/) and [Ornithe Meta](https://meta.ornithemc.net/) for the target, not a release-number heuristic. A port to another mapping generation on the *same* Minecraft version can require new mod dependencies and completely different intermediate symbols. A `-client` Gen 1 jar is not a Gen 2 development dependency. Check actual artifacts; an upstream tag or hosting site's Minecraft label is not sufficient.

## Change one dimension at a time

1. **Inventory features and hooks.** For every mixin, packet, resource, registry entry and optional integration, identify where it runs and its observable behaviour. If backporting from modern Fabric/Yarn, use those sources to understand intent; locate the equivalent vanilla operation in Feather rather than mechanically translating imports.
2. **Choose a strategy.** For a naming-only change within one generation, compare named ↔ Calamus IDs in the old and new mappings. [Feather Diff](https://ornithemc.net/featherDiff) can reveal renames; verify signatures and behaviour in both jars. Across generations, don't equate intermediate IDs. Where possible keep the game fixed and compare each side's mapping through its original obfuscated owner/name/descriptor, then port the game separately. Obfuscated names on different game versions are **not** stable either.
3. **Update the build and metadata together.** Select the proper template layout, normalized Minecraft constraint, archive classifier/side, new patch builds before Feather, loader and matching module variants. Account for version catalogs and split subprojects. Pick a compatible Gradle JVM without unnecessarily changing the mod's bytecode level. Resolve dependencies before editing Java to distinguish resolution from name changes.
4. **Port the behaviour**, starting with shared logic. Do not assume the destination has an integrated server, custom payload transport, resource packs, string registry IDs, block states, JSON language files or the same input backend. Inspect how vanilla implements it in that version. Numeric registries/metadata and later flattened registries can need an explicit data conversion; do not load a real save to experiment. Use a disposable world for testing. Re-derive mixin targets and call sites (`ornithe-mixins`), not just the enclosing class.
5. Build each supported artifact. Launch the applicable client/server configurations; exercise the changed hooks, including a real connection for a networked feature. Report skipped tests and incompatible features. For multi-version maintenance, share game-independent logic and isolate adapters/source sets where signatures diverge. Do not widen `minecraft` ranges just because two versions compile.

For a small, reproducible naming change, compare the [two Gen 2 Feather builds for 1.7.2](https://meta.ornithemc.net/v3/versions/gen2/feather/1.7.2). Both map the intermediary class `net/minecraft/unmapped/C_95462098`. Build 1 names it `net.minecraft.client.gui.screen.TitleScreen`; build 2 names it `net.minecraft.client.gui.screen.menu.TitleScreen`. If a template import breaks on that bump, update the named reference and recheck its members. The Minecraft version and intermediary generation did not change.

## When the mappings look incomplete

- First inspect the resolved Feather sources or mapping files for this exact ID/side. Unnamed members may retain a Calamus name. Missing `throws`, generics, or inner classes may be a missing **Raven**, **Sparrow**, or **nests** patch rather than a deleted method. [Sparrow and Raven](https://github.com/OrnitheMC/sparrow-and-raven) explains their roles.
- For a difficult behavioural change, [GitCraft](https://github.com/OrnitheMC/gitcraft) can build a **local, personal** history of decompiled versions using the Ornithe manifest, Feather and the selected intermediary generation. Limit it to the versions needed. Share mapping references and your own mod diff, not the generated Minecraft sources, repository or jars.
- [Calamus](https://github.com/OrnitheMC/calamus) and [Feather](https://github.com/OrnitheMC/feather) are mapping projects. [Keratin](https://github.com/OrnitheMC/keratin) is their Gradle tooling; ordinary mods **consume** the published mappings using [Ploceus](https://github.com/OrnitheMC/ploceus). Do not turn a mod into a mapping build to fix an import.

## Common mistakes

- Changing Minecraft, loader and mapping generation together without retaining a working comparison point.
- Assuming every pre-1.3 target needs two subprojects or every Gen 2 target has both game sides.
- Replacing a vanished feature with a no-op just to make the build green, or declaring a backport complete after `compileJava`.
- Shipping a mod or optional dependency remapped for a different intermediary generation.
