---
description: Scaffold and build an Ornithe mod for an exact historical Minecraft game, loader, mapping generation and environment using the official template and published artifacts.
agent: build
subagent: false
---

# /ornithe/new [mod name]

Load `ornithe-project-setup` with OpenCode's `skill` tool. Use `$ARGUMENTS` as the proposed display name. Work from the intended mod root; use `./gradlew` or `.\gradlew.bat` in PowerShell.

1. Ask for the desired Minecraft version if missing. Follow **Select a supported Minecraft target** in `ornithe-project-setup`: match the full ID in its bundled list; explicit `latest` means `1.14.4`. For an unlisted ID, warn, ask for a listed replacement and wait. Once validated, establish the name, derived mod ID, Java package, loader, mod sides and destination directory. Offer Fabric and the published stable Calamus generation unless the user or dependencies require another combination. Confirm before writing into an existing nonempty project.
2. Resolve the game and available physical sides, Feather and Calamus, compatible Loom/Ploceus, patch builds and requested library variants from [Develop](https://ornithemc.net/develop/) and [Meta](https://meta.ornithemc.net/). Record the versions used. Early Classic clients and separately versioned Alpha servers require exact archive IDs. If a necessary artifact or hook is absent, explain the missing piece and offer verified alternatives; do not silently select another game, loader or generation.
3. Start from the matching [official template](https://github.com/OrnitheMC/ornithe-mod-template), including its real Gradle wrapper. Adapt single-project, sided subprojects or single-game-side configuration as appropriate. Set only applicable build inputs; declare patches before Feather mappings. Use the selected loader's manifest, normalized game version and matching runtime module IDs. Wire the smallest actual entrypoint that demonstrates the requested side. Omit unused demo mixins and metadata for files that do not exist. Carry across appropriate ignore/line-ending rules. Ask before selecting a license on the user's behalf.
4. Run the wrapper's `build` task, fixing the first concrete failure until it passes or an identified dependency is unavailable. Inspect the remapped jar(s) for expanded metadata, entrypoints and resources. Report paths, versions, game sides and what was tested. Give the actual run task for each available side; don't claim a client/server launch unless it was run.
