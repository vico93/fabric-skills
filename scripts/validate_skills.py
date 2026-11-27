#!/usr/bin/env python3
"""Validate the portable OpenCode bundle in .opencode/.

Checks:
  - Markdown definitions start with valid YAML frontmatter and have a prompt body
  - each topic skill's `name` matches its kebab-case directory
  - `description` is present and long enough to say WHEN to use the component
  - topic skills have a "## Common mistakes" section
  - the published commands and reviewer exist with their intended execution modes
  - the bundle includes its supported Minecraft version list and the repository license
  - no obvious hardcoded secrets or personal paths

Exit code 0 when everything passes, 1 otherwise. Requires PyYAML.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / ".opencode"
SKILL_IDS = {
    "ornithe-project-setup", "ornithe-mixins", "ornithe-client-rendering", "ornithe-networking",
    "ornithe-config-and-keybinds", "ornithe-version-porting", "ornithe-crash-debugging", "ornithe-release",
}
WORKFLOW_FIELDS = {
    "commands/ornithe/new.md": {"agent": "build", "subagent": False},
    "commands/ornithe/port.md": {"agent": "build", "subagent": False},
    "commands/ornithe/check.md": {"agent": "plan", "subagent": True},
    "agents/ornithe-mixin-reviewer.md": {"mode": "subagent"},
}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
MIN_DESCRIPTION = 40
MAX_DESCRIPTION = 1024

SUSPICIOUS = [
    (re.compile(r"(?i)(api[_-]?key|token|secret|password)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}['\"]"), "hardcoded credential"),
    (re.compile(r"(?i)\b(ghp|gho|ghs|github_pat)_[A-Za-z0-9_]{20,}"), "GitHub token"),
    (re.compile(r"\bmrp_[A-Za-z0-9]{20,}"), "Modrinth token"),
    (re.compile(r"(?i)[A-Z]:\\Users\\[^\\\s]+"), "Windows user path"),
    (re.compile(r"/home/[a-z_][a-z0-9_-]*/"), "Linux home path"),
]


def parse_frontmatter(path: Path, errors: list[str]) -> tuple[dict | None, str]:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        errors.append(f"{path}: missing YAML frontmatter (--- ... ---) at the top")
        return None, text
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        errors.append(f"{path}: frontmatter is not valid YAML: {exc}")
        return None, text
    if not isinstance(data, dict):
        errors.append(f"{path}: frontmatter must be a mapping")
        return None, text
    if not text[match.end():].strip():
        errors.append(f"{path}: empty Markdown body")
    return data, text


def check_skill(path: Path, data: dict, text: str, errors: list[str]) -> None:
    name = data.get("name")
    if name is None:
        errors.append(f"{path}: missing `name`")
    elif not isinstance(name, str) or not NAME_RE.fullmatch(name):
        errors.append(f"{path}: `name` must be kebab-case, got {name!r}")
    elif name != path.parent.name:
        errors.append(f"{path}: `name` is {name!r} but should match {path.parent.name!r}")
    if "## Common mistakes" not in text:
        errors.append(f"{path}: topic skills must have a '## Common mistakes' section")


def check_description(path: Path, data: dict, errors: list[str]) -> None:
    description = data.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{path}: missing `description`")
    elif len(description.strip()) < MIN_DESCRIPTION:
        errors.append(f"{path}: `description` is too short to say when to use it ({len(description)} chars)")
    elif len(description) > MAX_DESCRIPTION:
        errors.append(f"{path}: `description` is longer than {MAX_DESCRIPTION} chars")


def check_secrets(path: Path, text: str, errors: list[str]) -> None:
    for pattern, label in SUSPICIOUS:
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            errors.append(f"{path}:{line}: possible {label}: {match.group(0)[:40]!r}")


def check_game_versions(errors: list[str]) -> None:
    path = BUNDLE / "skills/ornithe-project-setup/references/minecraft-versions.txt"
    if not path.is_file():
        errors.append(f"{path}: missing supported Minecraft version list")
        return

    versions = path.read_text(encoding="utf-8").splitlines()
    if not versions or versions[0] != "1.14.4" or versions[-1] != "c0.0.12a_03-200018":
        errors.append(f"{path}: expected selector order from 1.14.4 to c0.0.12a_03-200018")
    if any(not version or version != version.strip() for version in versions):
        errors.append(f"{path}: expected one exact game ID per line")
    if len(versions) != len(set(versions)) or "latest" in versions:
        errors.append(f"{path}: the selector list must not contain duplicates or the 'latest' alias")


def main() -> int:
    errors: list[str] = []
    skill_files = sorted((BUNDLE / "skills").glob("*/SKILL.md"))
    command_files = sorted((BUNDLE / "commands").rglob("*.md"))
    agent_files = sorted((BUNDLE / "agents").rglob("*.md"))
    files = skill_files + command_files + agent_files

    for missing in sorted(SKILL_IDS - {path.parent.name for path in skill_files}):
        errors.append(f"missing .opencode/skills/{missing}/SKILL.md")
    for relative in WORKFLOW_FIELDS:
        if not (BUNDLE / relative).is_file():
            errors.append(f"missing .opencode/{relative}")

    for path in files:
        data, text = parse_frontmatter(path, errors)
        check_secrets(path, text, errors)
        if data is None:
            continue
        check_description(path, data, errors)
        if path in skill_files:
            check_skill(path, data, text, errors)
        required_fields = WORKFLOW_FIELDS.get(path.relative_to(BUNDLE).as_posix(), {})
        for key, expected in required_fields.items():
            actual = data.get(key)
            if type(actual) is not type(expected) or actual != expected:
                errors.append(f"{path}: expected `{key}` to be {expected!r}, got {actual!r}")

    check_game_versions(errors)
    license_file = BUNDLE / "LICENSE.ornithe-skills"
    repository_license = (ROOT / "LICENSE").read_text(encoding="utf-8")
    if not license_file.is_file() or license_file.read_text(encoding="utf-8") != repository_license:
        errors.append(".opencode/LICENSE.ornithe-skills must be a copy of LICENSE")

    for error in errors:
        print(f"ERROR {error}")

    if errors:
        print(f"\n{len(errors)} problem(s) validating the OpenCode bundle.")
        return 1

    print(
        f"OK: {len(skill_files)} skill(s), {len(command_files)} command(s), "
        f"{len(agent_files)} agent(s), and license are valid."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
