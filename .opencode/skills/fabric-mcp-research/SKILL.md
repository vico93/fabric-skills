---
name: fabric-mcp-research
description: Research Minecraft and Fabric modding with the MCModding-MCP and Minecraft-Wiki-MCP tools. Use when creating, changing, porting, debugging or investigating mod code, Fabric APIs, mappings, vanilla blocks, items, entities, registries, recipes, structures, world generation or game mechanics.
---

# Fabric and Minecraft MCP research

Use the connected Minecraft research MCP servers as the primary external references for modding and vanilla behavior. These tools are available in the intended OpenCode setup. Inspect the tools actually exposed by the MCP connection; tool names below describe the documented capabilities and may appear under client-specific aliases.

## Which server to use

### MCModding-MCP — Fabric and modding implementation

Use this server for Java/Fabric implementation details:

- Fabric documentation and concepts: `search_fabric_docs`, `explain_fabric_concept`.
- Version-specific code examples: `get_example`.
- Minecraft/Fabric mappings, classes and signatures: `get_minecraft_version`, `search_mappings`, `get_class_details`, `lookup_obfuscated`, `get_method_signature`, `browse_package`.
- Existing mod implementations: `search_mod_examples`, `get_mod_example`, `list_canonical_mods`, `list_mod_categories`.

Prefer documentation and examples matching the project's exact Minecraft and Fabric versions. Check the tool's available filters before assuming an example can be restricted to a particular version. Treat examples from another version as leads, not as drop-in code.

### Minecraft-Wiki-MCP — vanilla game behavior

Use this server to understand vanilla Minecraft:

- Block, item, entity and biome behavior and properties.
- Recipes, structures, world generation, game rules and gameplay mechanics.
- Historical behavior or feature changes where the wiki documents them.

Recommended workflow: `minecraft_wiki_search` → `minecraft_wiki_get_page` for the page summary/table of contents → `minecraft_wiki_get_section` for the relevant detail. Resolve redirects when needed.

The wiki is a gameplay/reference source, **not** a source for Java class names, Fabric API signatures, mappings or mod implementation patterns. Use MCModding-MCP and the project's actual sources for those.

## Research workflow

1. **Identify the target.** Read the project's Minecraft version, loader, Fabric API, Loom, Java and mappings from its build files and metadata. Distinguish stable releases from snapshots, pre-releases and release candidates.
2. **Search for the implementation.** Query MCModding-MCP with the exact version and concept. Prefer official Fabric documentation and matching examples; inspect class details and method signatures before writing code.
3. **Check vanilla semantics.** When implementation depends on how Minecraft itself behaves, query Minecraft-Wiki-MCP for that mechanic or game object. Do not call both servers for every task; use the one relevant to the uncertainty.
4. **Verify against the checkout.** Compare findings with Gradle dependencies, generated Minecraft sources, source jars, mappings, access wideners and existing project code. The checked-out dependency is authoritative for what actually compiles in this project.
5. **Implement narrowly.** Use verified names and signatures. Preserve the project's architecture and version era; avoid speculative rewrites.
6. **Validate.** Run the narrowest relevant compile/build or runtime check. A successful search is not a substitute for compilation or behavior testing.
7. **Report evidence.** State which version and sources were checked, and distinguish confirmed facts from assumptions.

## Missing documentation, snapshots and pre-releases

An empty MCModding-MCP result does **not** prove that an API or feature does not exist. The index may not yet contain snapshots, pre-releases, release candidates, a just-released stable version or newly published changes: it is rebuilt from the official Fabric and NeoForge documentation on a schedule (weekly at the time of writing), so it trails both the game release and the documentation itself. Call `get_minecraft_version` (type `all`) to see which versions the local index actually contains before trusting or dismissing a result.

When exact-version documentation is missing:

1. Search official Fabric documentation, release notes, Fabric API changelogs and the relevant official source repositories for the target version.
2. Inspect the actual target artifacts and generated sources: Gradle dependency metadata, resolved jars, source jars, mappings, class files and method signatures. Use the MCP mapping/class tools where they have relevant data.
3. Use the nearest documented stable version only to form a hypothesis. Compare its classes and signatures with the target artifacts before reusing anything.
4. Search real mods targeting the same game version when available. Treat other versions as comparative evidence, not proof.
5. If the target artifacts are not published or cannot be inspected, stop short of inventing an API. Explain what is blocked and offer a minimal, clearly labelled hypothesis only if useful.

Never repeat the same unsuccessful search without changing the query or evidence source. Do not claim a tool checked a version or source that it did not actually return.

## Evidence labels

Use these labels in plans, notes and final reports when uncertainty matters:

- **DOCUMENTED** — stated by version-matched official documentation or a relevant reference page.
- **SOURCE-VERIFIED** — confirmed in the actual target dependency, generated sources, source jar, mappings or source repository.
- **INFERRED** — a reasoned conclusion based on adjacent versions or indirect evidence; not yet confirmed for the target.
- **UNVERIFIED** — plausible but not checked against adequate evidence.
- **BLOCKED** — could not be verified because required docs or artifacts are unavailable.

A method shown in a code example is not automatically SOURCE-VERIFIED. Do not promote INFERRED or UNVERIFIED details to confirmed facts in prose or code comments.

## Common mistakes

- Using Minecraft Wiki pages to infer Java APIs or Fabric method signatures.
- Treating an empty MCP search result as proof that a feature does not exist.
- Copying a code example from a different Minecraft/Fabric version without checking the target sources.
- Assuming a pre-release is indexed just because the latest stable version is.
- Repeating searches instead of switching to official changelogs, artifacts or generated sources.
- Reporting a build or runtime behavior as verified when it was not actually run.
