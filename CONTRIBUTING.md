# Contributing to Ornithe skills for OpenCode

Contributions to the `ornithe` branch should identify the exact Minecraft ID, game side,
loader, Calamus generation and Feather build behind a correction.

## Ground rules

1. **Look up dependency versions.** Skills tell the agent where to look versions up
   ([Develop](https://ornithemc.net/develop/) and [Ornithe Meta](https://meta.ornithemc.net/)).
   Label concrete examples with their verified target. Pin versions in the buildable fixture.
   The [supported game IDs](.opencode/skills/ornithe-project-setup/references/minecraft-versions.txt)
   are the `option` values of Develop's `version-list` datalist, one per line in selector order.
   Preserve capitalization, spaces, punctuation and build suffixes when updating the list.
2. **Verify every code example** against real sources for the version it claims (see below).
   If you can't verify something, say so in the text ("check the exact name in your sources").
3. **Explain how to detect** which API applies when it differs between versions.
4. **Every topic skill ends with `## Common mistakes`**: the concrete errors LLMs make.
5. **English only**, no personal data, no real tokens - even fake-looking tokens trip the
   secret scanner. Use placeholders like `YOUR_NAME`, `examplemod`, `com.example`.

## Repository layout

```
.opencode/skills/<topic>/SKILL.md   topic skills (loaded when relevant)
.opencode/commands/ornithe/*.md     /ornithe/new, /ornithe/port and /ornithe/check
.opencode/agents/ornithe-mixin-reviewer.md  read-only mixin review subagent
.opencode/LICENSE.ornithe-skills    license shipped with the bundle
examples/example-mod/               a mod that must always build
scripts/validate_skills.py          frontmatter + hygiene checks (run in CI)
.githooks/pre-commit                local secret guard
```

## Skill format

```markdown
---
name: ornithe-something           # must equal the directory name, kebab-case
description: What it covers. Use when <concrete situations that should trigger it>.
---

# Title

Step 0 - detect the version/era when it matters.
Concrete instructions with correct, minimal code.

## Common mistakes
- ...
```

The `description` is what OpenCode reads to decide whether to load the skill. Name the situations
and keywords a user would actually type ("HUD", "crash", "packet", "port to b1.7.3").

Edit the files in `.opencode/` directly. For a slash command, put the prompt in the Markdown
body and use `$ARGUMENTS` for user input. The path under `commands/` determines its name:
`commands/ornithe/new.md` becomes `/ornithe/new`.

## Verifying code against real sources

The example fixes one known combination: Minecraft 1.7.2, Fabric Loader and Calamus Gen 2.

```bash
cd examples/example-mod
./gradlew genSources        # decompiled Minecraft for the version in gradle.properties
```

Open the generated sources in the IDE or inspect the named jar reported by Loom. Verify every
vanilla class, method and descriptor against that build and side. For library APIs inspect the
matching game variant of [OSL](https://github.com/OrnitheMC/ornithe-standard-libraries) or
[OXL](https://github.com/OrnitheMC/ornithe-extended-libraries). For a different target use the
appropriate template and set of mappings/patches; changing `minecraft_version` alone isn't a port.
Do not commit or distribute decompiled game sources.

## Running the checks locally

```bash
python -m pip install pyyaml
python scripts/validate_skills.py          # skills, commands, reviewer and bundled license
(cd examples/example-mod && ./gradlew build)
```

Open this checkout in OpenCode to try a change without publishing. For example,
`/ornithe/check examples/example-mod` audits the example mod. OpenCode picks up edits on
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
- Commit messages: imperative mood, e.g. `fix(networking): check OSL channel readiness`.

## Code of conduct

Be kind and constructive. Assume good faith; review the code, not the person.
