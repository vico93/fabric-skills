---
name: ornithe-release
description: Prepare and verify an Ornithe mod release, including remapped distribution jars, Calamus generation and side labels, legacy Minecraft version tags, OSL runtime dependencies and publishing via GitHub, Modrinth or CurseForge.
---

# Release an Ornithe mod

## Identify the deliverables

Write down the exact game ID(s), loader(s), Calamus generation, environment, Java runtime and required OSL/OXL modules actually tested. Derive them from the build **and** expanded loader metadata (`ornithe-project-setup`). A Fabric-loader label does not convey that a mod needs Ornithe's intermediary mappings. Put the generation and intended side in the release notes and distinguish different artifacts in filenames/artifact names when publishing multiple variants.

- Use the mod's existing version convention. If using SemVer, increment the mod version for changes; `+mc1.7.2` is descriptive build metadata, not a compatibility range or a higher-precedence version. Use the exact normalized Minecraft constraint in metadata when only one version was verified.
- A Gen 1 split template can produce **two remapped jars**, one per side; a client-only mod produces one intended artifact. A merged development jar doesn't establish that the mod works on both sides. Never label an untested Quilt or Gen 1 variant compatible with a Fabric/Gen 2 build by default.

## Build and inspect

1. Build from the intended revision with its committed wrapper (`./gradlew build` or `.\gradlew.bat build`). Pin Loom, Ploceus, loader, Feather, patch builds and library versions; record unavoidable snapshots explicitly. Keep timestamps/file order reproducible for archive tasks. Do not include the Gradle caches or generated game sources in the release.
2. Identify the **remapped** distribution output of each build/subproject. Open it: the loader's mod metadata must contain the final mod version, correct game constraint, entrypoints and required runtime module IDs; listed mixin configs, access files, icons, translations and license must exist. Check `META-INF/MANIFEST.MF`: the 1.7.2 example built with Ploceus has `Calamus-Generation: 2` and `Fabric-Mapping-Namespace: intermediary`. Inspect remapped mixin selectors or the refmap according to the Loom version. A `-dev`, `-sources` or plain named jar is not the runtime download.
3. Install only the runtime artifact and declared dependencies in a fresh matching Ornithe profile. Test initialization and the advertised feature on each supported side. For a split release check the correct jar starts on each side; for networked features connect real peers. Record unavailable tests as such.

## Publish only to real target labels

Describe the exact Ornithe target in the changelog and install instructions, including which loader and generation users should select and which libraries to install. On Modrinth or CurseForge check that the service actually offers that game version and loader tag. Do not attach a historical build to the nearest modern release just to make an upload succeed. If a host lacks the target, a clearly labelled GitHub Release is an alternative; confirm the destination with the maintainer.

For release automation, build/test before upload, select the exact artifact(s) rather than `build/libs/*.jar`, and scope publishing to an authorized tag or manual release. Pin third-party Actions to reviewed commit SHAs; use read-only checkout/build permissions and grant `contents: write` only to the GitHub release job if needed. Supply hosting tokens via `${{ secrets.MODRINTH_TOKEN }}` / `${{ secrets.CURSEFORGE_TOKEN }}` only to the publishing step. Do not publish from untrusted PR jobs. Preparing a workflow or previewing release notes is not authorization to push tags or upload artifacts.

## Common mistakes

- Uploading all jars from the build directory, or overwriting a client artifact with the server artifact under the same name.
- Declaring generic Fabric API instead of the specific `osl-*` modules used, bundling Minecraft or leaking generated GitCraft history.
- Treating one successful compile as evidence for every listed game from `c0.0.12a_03-200018` through `1.14.4`.
- Hardcoding credentials in Gradle or putting tokens in console output or release notes.
