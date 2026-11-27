## What and why

<!-- What does this change, and what was wrong or missing before? -->

## How it was verified

<!-- Exact Minecraft ID, game side, loader, Calamus generation and Feather build. Link the
     resolved OSL source/Ornithe metadata, named method descriptor or example build used. -->

## Checklist

- [ ] `python scripts/validate_skills.py` passes
- [ ] The example mod still builds (`cd examples/example-mod && ./gradlew build`), if touched
- [ ] No hardcoded versions to copy; version-dependent APIs explain how to detect the right one
- [ ] Topic skills keep their `## Common mistakes` section
- [ ] `CHANGELOG.md` updated under `[Unreleased]`
- [ ] No secrets, tokens, personal names, emails or local paths
