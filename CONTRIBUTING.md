# Contributing to fabric-skills

Thanks for helping make AI agents better at Fabric modding. The most valuable contributions are
**corrections**: Fabric and Minecraft rename things every release, and a skill that teaches a
stale name is worse than no skill.

## Ground rules

1. **No hardcoded versions to copy.** Skills tell the agent where to look versions up
   (fabricmc.net/develop, meta.fabricmc.net, Modrinth). Version numbers may appear only as
   examples of *format* or of *which era an API belongs to* (e.g. "renamed in 26.1").
2. **Verify every code example** against real sources for the version it claims (see below).
   If you can't verify something, say so in the text ("check the exact name in your sources").
3. **Explain how to detect** which API applies when it differs between versions.
4. **Every topic skill ends with `## Common mistakes`**: the concrete errors LLMs make.
5. **English only**, no personal data, no real tokens - even fake-looking tokens trip the
   secret scanner. Use placeholders like `YOUR_NAME`, `examplemod`, `com.example`.

## Repository layout

```
.opencode/skills/<topic>/SKILL.md   topic skills (loaded when relevant)
.opencode/commands/fabric/*.md      /fabric/new, /fabric/port and /fabric/check
.opencode/agents/mixin-reviewer.md  mixin review subagent
.opencode/LICENSE.fabric-skills     license shipped with the bundle
examples/example-mod/               a mod that must always build
scripts/validate_skills.py          frontmatter + hygiene checks (run in CI)
.githooks/pre-commit                local secret guard
```

## Skill format

```markdown
---
name: fabric-something            # must equal the directory name, kebab-case
description: What it covers. Use when <concrete situations that should trigger it>.
---

# Title

Step 0 - detect the version/era when it matters.
Concrete instructions with correct, minimal code.

## Common mistakes
- ...
```

The `description` is what OpenCode reads to decide whether to load the skill. Name the situations
and keywords a user would actually type ("HUD", "crash", "packet", "port to 26.3").

Edit the files in `.opencode/` directly. For a slash command, put the prompt in the Markdown
body and use `$ARGUMENTS` for user input. The path under `commands/` determines its name:
`commands/fabric/new.md` becomes `/fabric/new`.

## Minecraft research MCPs

The OpenCode bundle includes `fabric-mcp-research`, a shared research protocol for two MCP servers that are expected to be connected in the intended development environment:

- **MCModding-MCP** for Fabric documentation, version-specific examples, mappings, Minecraft classes/method signatures and existing mod implementations.
- **Minecraft-Wiki-MCP** for vanilla gameplay behavior and reference information such as blocks, items, entities, recipes, structures and mechanics. It is not a Java/Fabric API reference.

When contributing, keep these responsibilities distinct. An empty MCP search is not evidence that an API does not exist, especially for snapshots and pre-releases. Prefer version-matched official documentation, then inspect the actual target dependencies and generated sources. Label uncertain findings as `INFERRED`, `UNVERIFIED` or `BLOCKED`; do not present them as verified. The shared skill documents the expected research workflow and fallback procedure.

## Verifying code against real sources

Use the example mod as a sandbox for the newest version:

```bash
cd examples/example-mod
./gradlew genSources        # decompiled Minecraft for the version in gradle.properties
```

The sources jars end up under `.gradle/loom-cache/minecraftMaven/`. Search them (or open the
project in IntelliJ IDEA) for every vanilla class, method and descriptor you reference. For
Fabric API names, check the module sources in https://github.com/FabricMC/fabric-api at the tag
for that version. For older versions, change `gradle.properties` locally (do not commit) or use
the version selector on https://docs.fabricmc.net.

## Running the checks locally

```bash
python -m pip install pyyaml
python scripts/validate_skills.py          # skills, commands, reviewer and bundled license
(cd examples/example-mod && ./gradlew build)
```

Open this checkout in OpenCode to try a change without publishing. For example,
`/fabric/check examples/example-mod` audits the example mod. OpenCode picks up edits on
save; use `/reload` to force a refresh.

## Enable the pre-commit hook (recommended)

```bash
git config core.hooksPath .githooks
```

It blocks commits that add `.env`, key stores, private keys or token-like strings, and runs
[gitleaks](https://github.com/gitleaks/gitleaks) too if it is installed. CI runs gitleaks over
the full history on every push and pull request.

## Pull requests

- One topic per PR. Explain *what was wrong* and *how you verified the fix* (version + source).
- Update `CHANGELOG.md` under `## [Unreleased]`.
- If you change the example mod, it must still pass `./gradlew build`.
- Commit messages: imperative mood, e.g. `fix(networking): use clientboundPlay on 26.1+`.

## Code of conduct

Be kind and constructive. Assume good faith; review the code, not the person.
