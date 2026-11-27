---
name: ornithe-project-setup
description: Create, inspect or repair an Ornithe mod project for historical Minecraft Java Edition. Use for Fabric or Quilt Loader, Ploceus/Loom, Calamus generations, Feather mappings, OSL entrypoints, split game jars, Gradle configuration or an uncertain version ID.
---

# Set up an Ornithe mod

## Select a supported Minecraft target

When a workflow needs the user's desired Minecraft version, use the [supported game IDs](references/minecraft-versions.txt) from the Ornithe Develop selector, one exact ID per line. The supported range is **`c0.0.12a_03-200018` through `1.14.4`, inclusive**.

1. If the user hasn't specified a target, ask which exact Minecraft version they want and wait. Only if they explicitly say `latest`, use **`1.14.4`** and tell them that's the Ornithe target.
2. Check the requested ID against a **whole line** in `references/minecraft-versions.txt`, relative to this skill's directory. Ignore surrounding whitespace or argument quotes; preserve case, internal spaces, punctuation and suffixes. For example, `3D Shareware v1.34`, `2.0-red` and `13w12~` are listed IDs. Numeric comparisons, prefix matches and release-only filters give wrong answers here.
3. If there is no exact match, **warn and ask again**: “`<input>` isn't a supported Ornithe target. Which listed Minecraft version from `c0.0.12a_03-200018` through `1.14.4` would you like instead?” Wait for the answer and repeat the check before looking up dependencies, planning the port, building or writing files. Never substitute a nearby version.

## Identify the target before writing build files

Ornithe brings Fabric and Quilt loaders to old Minecraft; a `fabric.mod.json` alone does not identify an Ornithe project. Look for Ploceus, `featherMappings`, Calamus or Ornithe Maven in the Gradle files, including `settings.gradle(.kts)`, version catalogs and subprojects. Record the exact **game ID, loader, Calamus generation, game sides that exist, and sides the mod needs**. Distinguish a client-only *mod* on a two-sided game from a game with no server binary. Preserve a working project's generation and loader.

After selecting a listed ID, use the [Develop selector](https://ornithemc.net/develop/) to check the actual combination. A listed game may lack a server, mappings for a particular generation, or a library needed for the mod.

For an agent without the interactive selector, start at [Ornithe Meta](https://meta.ornithemc.net/). These are JSON paths relative to `/v3/versions/`:

| Query | What to take from it |
|---|---|
| `intermediary_generations`, then `gen2/game` (or `gen1/game`) | Stable generation for a **new** project; exact game ID and environment. If a requested build is missing, report what you checked. |
| `<gen>/intermediary/<id>` and `<gen>/feather/<id>` | Calamus is the intermediate namespace; Feather is the human-readable namespace. Match generation, build and returned `environment` (`*`, `client`, `server`). Query the game ID, not a guessed `-client` coordinate. |
| `<gen>/fabric-loader` or `<gen>/quilt-loader` | Available loader builds. Use the matching loader and plugin repositories. |
| `raven/<id>`, `sparrow/<id>`, `nests/<id>` | Available patch builds and their sides: checked exceptions, generic signatures, nested classes respectively. Omit absent patches. They are build inputs, not mod dependencies. |
| `<gen>/osl/<osl-version>`, then `<gen>/osl/<module>/<id>/<base-version>` | Modules in an OSL release, then the variant published for this game. The bundle version and the module version are different. |

Inspect `https://ornithemc.net/mc-versions/<gen>/version/<id>.json`, especially `client`, `server`, `sharedMappings` and `normalizedVersion`. For example, the [Beta 1.7.3 manifest](https://ornithemc.net/mc-versions/gen1/version/b1.7.3.json) gives `b1.7.3` as the Gradle game ID and `1.0.0-beta.1.7.3` as its normalized loader version. An empty successful lookup means no result for that query; an unreachable service means unverified. Never substitute a nearby archive ID silently.

## Choose the project layout

Start with the [official mod template and its branches](https://github.com/OrnitheMC/ornithe-mod-template/branches). `gen2/fabric` shows a Gen 2 Fabric single project; `fabric/split` and `quilt/split` demonstrate sided Gen 1 subprojects. Use Develop's build blocks for the selected target, even when a template branch uses an older plugin spelling or default generation.

- With shared mappings, use the single-project template. Keep client classes and client mixins out of common initialization; a merged development jar does not make those classes available on a dedicated server.
- For example, **`b1.7.3`** has [separate Gen 1 Feather builds](https://meta.ornithemc.net/v3/versions/gen1/feather/b1.7.3) and [merged Gen 2 Feather mappings](https://meta.ornithemc.net/v3/versions/gen2/feather/b1.7.3). In the Gen 1 split layout, `client/` and `server/` each select their game jar, mappings, patches and OSL side; shared Java/resources compile into each. Build and identify both artifacts if both are supported. A modern Loom `src/client` source set is not a substitute for this layout.
- With only one game side, use the matching `clientOnlyMinecraftJar()` or `serverOnlyMinecraftJar()` and the mapping configuration shown by Develop. For example, [Classic `c0.0.12a_03-200018`](https://ornithemc.net/mc-versions/gen2/version/c0.0.12a_03-200018.json) is client-only; [Alpha `a0.2.8`](https://ornithemc.net/mc-versions/gen2/version/a0.2.8.json) is server-only. A Gen 2 Feather row with `environment: "*"` describes the mappings; it does not add a missing game binary. Early clients and their compatible servers can have **different version IDs**.

## Wire the build

1. Copy the wrapper and plugin repository setup from the appropriate template. Resolve a compatible **remapping Loom + Ploceus** pair (Develop matches major/minor); include the chosen loader's Maven and Ornithe Releases in `pluginManagement`. Only add Snapshots for an actual snapshot pin. Check the JDK that runs Gradle separately from the mod's target bytecode. The template compiles Java 8; set the release, Java syntax, mixin level and runtime requirements consistently.
2. Set the intermediary generation explicitly where supported (`ploceus { setIntermediaryGeneration(2) }` for Gen 2). Minecraft is `com.mojang:minecraft:<id>` and the loader is a mod dependency (`net.fabricmc:fabric-loader` or `org.quiltmc:quilt-loader`). Declare the selected exception, signature and nests patches **before** `mappings ploceus.featherMappings(...)`; Ploceus uses them when it configures mappings. Keep side-specific declarations from Develop. Numeric Feather and patch builds are independent.
3. Add [Ornithe Standard Libraries](https://github.com/OrnitheMC/ornithe-standard-libraries) only as needed. `ploceus.dependOsl(project.osl_version)` supplies published modules for a merged setup; the Gen 1 split template also passes `project.environment`. For individual modules, check the overload in the **installed Ploceus version**. For [Ornithe Extended Libraries](https://github.com/OrnitheMC/ornithe-extended-libraries), check the actual module, artifact, generation and manifest (`oxl`/`oxl-core` upstream); it is optional and not a drop-in Fabric API.
4. Set the mod ID, package and artifact name deliberately. Expand `${version}` in the selected metadata during `processResources`. Use Develop's **normalized Minecraft dependency** for historical IDs; retain the exact archive ID in the build. List the actual runtime module IDs and their module versions. Include only assets and mixin configs you supply.

A merged **Fabric / Gen 2** dependency block with all three patches published looks like this (properties resolved for that game; omit unused or unavailable inputs):

```groovy
ploceus { setIntermediaryGeneration(2) }

dependencies {
    minecraft "com.mojang:minecraft:${minecraft_version}"
    modImplementation "net.fabricmc:fabric-loader:${loader_version}"
    exceptions ploceus.raven(raven_build)
    signatures ploceus.sparrow(sparrow_build)
    nests ploceus.nests(nests_build)
    mappings ploceus.featherMappings(feather_build)
    ploceus.dependOsl(osl_version)
}
```

For a native Quilt build take the Quilt remapping plugin and `org.quiltmc:quilt-loader` from Develop; changing only the mod JSON filename does not change the loader. For a Gen 1 split build, apply each mapping configuration inside its subproject, with `clientOnlyMappings()` or `serverOnlyMappings()` as shown by the split template.

## Initialize on the right side

The template uses **OSL Entrypoints**. When it exists for the target, its keys and interfaces are:

| Key | Interface under `net.ornithemc.osl.entrypoints.api` | Method |
|---|---|---|
| `init` | `ModInitializer` | `init()` |
| `client-init` | `client.ClientModInitializer` | `initClient()` |
| `server-init` | `server.ServerModInitializer` | `initServer()` |

For Fabric put these in `fabric.mod.json` → `entrypoints` and declare `osl-entrypoints` in `depends`. For a native Quilt project use `quilt.mod.json` → `quilt_loader.entrypoints` and its dependency list; follow the Quilt template for environment and mixin metadata. A mod may legitimately use a different, verified bootstrap. For instance, the Classic client above has [Feather mappings](https://meta.ornithemc.net/v3/versions/gen2/feather/c0.0.12a_03-200018) but [no published Gen 2 OSL Entrypoints variant in this lookup](https://meta.ornithemc.net/v3/versions/gen2/osl/entrypoints/c0.0.12a_03-200018). Recheck it. A mixin-only feature can register a loader mixin config and target a verified vanilla hook without declaring an OSL initializer. If the requested feature requires initialization, locate and test a real startup hook for that build; a metadata key alone never calls code.

## Verify

From the mod root use its wrapper (`./gradlew`, or `.\gradlew.bat` in PowerShell). List `tasks --all`, build the intended projects, and inspect the remapped jar(s): metadata, entrypoints, client-only classes/configs and resources. Generate named sources using the task the project exposes. Smoke-test initialization on each supported side where possible and distinguish compilation from a successful launch.

## Common mistakes

- Treating a listed Classic client as a guarantee of OSL, multiplayer or a server.
- Using Yarn, Mojang names, Fabric API, or non-remapping Loom in a Feather project.
- Mixing Gen 1 and Gen 2 artifacts, or using a newer OSL module's names against an older jar.
- Substituting Fabric's conventional `client` / `onInitializeClient` for OSL's `client-init` / `initClient`.
- Declaring `minecraft: "*"`, hardcoding Java 25 bytecode, or publishing the `-dev` jar.
