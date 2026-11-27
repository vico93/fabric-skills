---
name: ornithe-crash-debugging
description: Diagnose Ornithe mod failures in Gradle, loader resolution, entrypoints, mixin application or gameplay. Use with Ploceus/Feather errors, missing OSL modules, legacy client or server crashes, and jars that work in development but fail when installed.
---

# Diagnose the first actionable failure

Get the exact game/side, loader, Calamus generation, Feather build, mod versions, JVM and command/profile used. Is this the Gradle dev run or an installed remapped jar? Capture the **first failing phase** and the first relevant cause and stack frame, not just the final `InvocationTargetException` or a launcher exit code. Ask for the relevant excerpt with tokens, addresses and personal paths redacted.

Use console/launcher output as well as the actual run directory. `logs/latest.log`, `crash-reports/` and `hs_err_pid*.log` are useful **when present**. Earlier games can fail before they write a modern crash report. A split Gradle project can have different client/server run directories.

Check whether the reported error actually stopped the game. For example, the 1.7.2 client can log a missing `ServerGuiConsole` appender and a failed Realms connection yet still reach the title screen and invoke the mod's OSL entrypoint. If the requested feature fails after that, trace that feature's hook instead.

| Symptom / phase | What to check next |
|---|---|
| Plugin not found, `NoSuchMethodError` configuring Gradle | Inspect `pluginManagement` repositories, wrapper/Gradle JVM, remapping Loom ID and the compatible Loom/Ploceus release line. This is separate from the Java version in the mod manifest. |
| Missing game, Feather, nests, exceptions or signatures | Compare the requested game ID, **generation and side** to [Develop](https://ornithemc.net/develop/) and the [published metadata](https://meta.ornithemc.net/). Check patch declarations precede mappings. Missing artifact, HTTP failure and wrong classifier require different fixes. |
| Loader rejects dependency set | Read the actual runtime jar's `fabric.mod.json` or `quilt.mod.json`, normalized Minecraft constraint, Java level, required module IDs and versions. The OSL umbrella version is not the `osl-entrypoints` version. Check the real installed mods, including nested or duplicate copies. |
| The mod loads but nothing initializes | Verify manifest entrypoint key, interface, method, side, class name, **module that invokes it** and timing. With OSL, for example, `client-init` invokes `initClient()`; `client`/`onInitializeClient()` is a different contract. |
| `ClassNotFoundException` / `NoClassDefFoundError` | Use the *first* missing class or failed initializer. Client input/render classes cannot load on a server. Also check wrong Gen 1 side, absent runtime-only module, or named/dev jar installed instead of remapped output. |
| `NoSuchFieldError`, `NoSuchMethodError`, `AbstractMethodError` in game | Compare **resolved** vs **installed** dependencies and namespace/generation (look for `Calamus-Generation` in the jar's `META-INF/MANIFEST.MF`). Verify owner, name, descriptor and staticness in the correct game's class. A stale mod compiled for a different intermediate ID may have a plausible-looking class name. |
| `InvalidMixinException`, invalid target, zero injection matches | Find the specific mixin, target and selector. Check the named jar for that game/side, loader metadata/config section, and the selectors in the final remapped jar. Then check transformed bytecode and competing mixins (`ornithe-mixins`). |
| Native window or input failure | Check the actual LWJGL/native version, OS/architecture, Java runtime and availability of a display; distinguish an unavailable graphical environment from a mod init failure. |

## Narrow and verify

1. Reproduce in the smallest disposable instance with the **same** target and required dependencies. Use a copy of a world when save formats differ. Keep a record of the original working set. For a suspected interaction add optional mods back in groups.
2. For build failures rerun the specific task with `--stacktrace`. Use `dependencies` / `dependencyInsight` on the failing project's actual configuration. Inspect generated sources, mapping or cache paths reported by Gradle. Don't start by wiping the entire Gradle cache; repair or refresh a specific corrupt dependency only after identifying it.
3. For a dev-only success compare the produced distribution jar, included resources/mixin configs and any expected refmap, then launch the same installed profile. For desync, capture both ends and compare the first protocol/channel disagreement (`ornithe-networking`).
4. Report: evidence → root cause (or bounded hypothesis) → smallest fix → exact rebuild/relaunch and outcome. If all you have is the wrapper error, name the missing log or manifest rather than guessing a game API.

## Common mistakes

- Looking up an obfuscated stack trace against a different client, server or Calamus generation.
- Labelling a missing early-game server, OSL variant or crash-report directory as a broken installation.
- Setting `require = 0`, changing a mixin priority, or downgrading unrelated dependencies to suppress the first error.
- Calling the crash fixed because a Gradle configuration task passed without reproducing the failing launch.
