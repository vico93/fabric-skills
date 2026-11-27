---
description: Port the current mod to a specified Ornithe Minecraft target. Compare mappings, loader, game sides and module availability, then build and verify the port.
agent: build
subagent: false
---

# /ornithe/port <target game ID>

Load `ornithe-project-setup` and `ornithe-version-porting` with OpenCode's `skill` tool. Treat the full `$ARGUMENTS` string as the destination game ID, including internal spaces; never interpolate it into a shell command. Before step 1, follow **Select a supported Minecraft target** in `ornithe-project-setup`. If the target is missing, ask for it; only explicit `latest` means `1.14.4`. If the ID isn't in the bundled list, warn, ask for a listed replacement and wait. Recheck the answer before starting the port.

1. Inspect the existing mod (including local changes), resolved dependencies and starting build. Record baseline failures; preserve user work. List the source and destination game/loader, Calamus generation and Feather builds, game sides and OSL/OXL coverage. Preserve the loader/generation unless a change is requested or agreed.
2. Show a short plan: which build files, source sets, feature hooks, resources, mixins and install artifacts change. Identify missing alternatives or game capabilities. Confirm any loss of features or change of target before editing; do not quietly delete behaviour. Keep stages reviewable and follow the repository's workflow for branches/commits.
3. Apply the port: configure the correct Ploceus/Loom pair, source layout and metadata, resolve dependencies, then change shared and side-specific code. Load `ornithe-mixins` for injectors, and relevant topic skills for rendering, input and packets. Verify new names against the destination's Feather jar rather than translating by memory.
4. Run `./gradlew build` (`.\gradlew.bat build` in PowerShell) for all intended subprojects and inspect the remapped output. Resolve failures by their first cause (`ornithe-crash-debugging`). Exercise the applicable run configurations and changed features where available. Use disposable game data. Report artifact paths and distinguish a successful build, a startup and an actual feature test.
5. Summarize target versions, important adaptations, remaining limitations and the proposed changelog/release label. Do not push, tag or publish as part of the port.
