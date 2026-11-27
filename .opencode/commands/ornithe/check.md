---
description: Audit an Ornithe mod's game, loader, Calamus/Feather generation, sided build, metadata, OSL dependencies and mixins; report prioritized findings without editing the project.
agent: plan
subagent: true
---

# /ornithe/check [path]

Audit the mod at the path in `$ARGUMENTS`, or the current directory if none is supplied. Interpret “zero-write” as an audit option rather than part of the path. Resolve the path as data. Use native read/search tools. Load `ornithe-project-setup`, `ornithe-mixins`, `ornithe-networking` (if relevant) and `ornithe-release` with the `skill` tool. Do not edit source/configuration or apply fixes. If a deep mixin review is requested, use `ornithe-mixin-reviewer`.

| Inspect | Evidence to check |
|---|---|
| Target and build | Read settings, wrapper, properties/catalog and subprojects. Identify exact game ID, actual loader, mapping generation, mod and game sides, Feather/patch builds, Loom/Ploceus compatibility, Java build JVM vs runtime bytecode. Compare published variants in Ornithe Meta. Distinguish missing support from failed lookup and an available update from a defect. |
| Layout and packaging | Single-project, Gen 1 split, or one available game side? Inspect per-side jars, mappings, tasks and runtime module availability. Common code must not reference client classes on servers. A lack of `src/client` is **not** by itself a finding. |
| Loader metadata | Inspect `fabric.mod.json` or `quilt.mod.json`, its expanded version, normalized Minecraft constraint, environment, entrypoint key/interface/method, actual runtime dependencies (OSL module IDs and versions), mixin configs, access files and referenced resources. Declaring a key does not supply its invoker. |
| Mixins and feature APIs | Verify target and descriptor in the exact Feather jar and side; check hooks against the resolved library. Audit channel registration, threading, server authority and client-only rendering/input as applicable. Mark unavailable sources as unverified. |
| Release | Check distribution jars vs named/dev/sources jars, honest supported targets, secret handling in tracked files/workflows, wrapper and release pins. Report paths/line numbers without repeating any credential values. |

Use the project's wrapper (`./gradlew build` or `.\gradlew.bat build`) if a build is permitted. Gradle writes outputs/caches and may download dependencies. For a **zero-write** audit, denied execution, or an untrusted build the user does not wish to execute, skip it and report `NOT RUN` with the reason. Do not generate sources in a zero-write audit; inspect those already available.

Report the game, loader, generation, side(s), mappings and modules checked, then **Build: PASS / FAIL / NOT RUN**. List findings in severity order as `file:line` → evidence → impact → specific fix. Separate verified facts, unavailable artifacts and untested launches. If no issues were found, say what was actually checked.
