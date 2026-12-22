#!/usr/bin/env python3
#
# Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
#
"""Lint this repository's skills, links and British English prose.

Checks, with no dependencies beyond the standard library (PyYAML is used
when available for frontmatter parsing, with a small fallback parser):

* every skills/*/SKILL.md has valid frontmatter with name/description;
* name matches its directory and is lowercase-hyphenated;
* metadata.scope is "tool" (skills) or "repo" (skill-creator only);
* required sections (when to use / when not to use, core workflow,
  failure modes, references);
* relative Markdown links resolve to existing files;
* US spellings are flagged in prose outside code blocks/inline code
  (upstream identifiers quoted in backticks are therefore exempt).

Exit code is non-zero if any check fails. Run: python scripts/lint_skills.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

US_SPELLINGS = {
    "optimization": "optimisation",
    "optimizations": "optimisations",
    "optimize": "optimise",
    "optimized": "optimised",
    "organization": "organisation",
    "organizations": "organisations",
    "behavior": "behaviour",
    "behaviors": "behaviours",
    "customize": "customise",
    "customized": "customised",
    "recognize": "recognise",
    "recognized": "recognised",
    "summarize": "summarise",
    "summarized": "summarised",
    "maximize": "maximise",
    "maximized": "maximised",
    "minimize": "minimise",
    "minimized": "minimised",
    "prioritize": "prioritise",
    "artifact": "artefact",
    "artifacts": "artefacts",
    "color": "colour",
    "center": "centre",
    "catalog": "catalogue",
    "utilize": "use (prefer the plain verb)",
}

REQUIRED_SECTIONS = {
    "when to use": r"when to use",
    "when not to use": r"not (to )?use|do not use",
    "core workflow": r"core workflow",
    "failure modes": r"failure modes",
    "references": r"references",
}

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Return flat frontmatter scalars (nested keys kept as 'metadata.scope')."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    block = text[4:end]
    data: dict[str, str] = {}
    try:
        import yaml  # type: ignore[import-not-found]

        parsed = yaml.safe_load(block) or {}

        def flatten(prefix: str, value: object) -> None:
            if isinstance(value, dict):
                for key, sub in value.items():
                    flatten(f"{prefix}.{key}" if prefix else str(key), sub)
            elif value is not None:
                data[prefix] = str(value)

        flatten("", parsed)
        return data
    except ImportError:
        current = ""
        for line in block.splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            if not line.startswith((" ", "\t")):
                current = ""
                if ":" in stripped:
                    key, _, value = stripped.partition(":")
                    if value.strip():
                        data[key.strip()] = value.strip().strip("\"'")
                    else:
                        current = key.strip()
            elif current and ":" in stripped:
                key, _, value = stripped.partition(":")
                data[f"{current}.{key.strip()}"] = value.strip().strip("\"'")
        return data


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`]*`", "", text)
    text = re.sub(r"https?://\S+", "", text)
    return text


def check_skill(path: Path, failures: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    meta = parse_frontmatter(text)
    if meta is None:
        failures.append(f"{path}: missing or unterminated YAML frontmatter")
        return
    name = meta.get("name", "")
    if not name:
        failures.append(f"{path}: frontmatter lacks 'name'")
    elif name != path.parent.name:
        failures.append(f"{path}: name '{name}' does not match directory '{path.parent.name}'")
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        failures.append(f"{path}: name '{name}' is not lowercase-hyphenated")
    if not meta.get("description"):
        failures.append(f"{path}: frontmatter lacks 'description'")
    elif len(meta["description"]) < 80:
        failures.append(f"{path}: description too short to route on (<80 chars)")
    scope = meta.get("metadata.scope", "")
    expected = "repo" if name == "skill-creator" else "tool"
    if scope != expected:
        failures.append(f"{path}: metadata.scope is '{scope}', expected '{expected}'")
    body = text[text.find("\n---\n") + 5 :] if "\n---\n" in text else text
    lowered = body.lower()
    for label, pattern in REQUIRED_SECTIONS.items():
        if not re.search(pattern, lowered):
            failures.append(f"{path}: missing required section: {label}")


def check_links_and_prose(path: Path, failures: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    # Templates are copied into SKILL.md locations before use, so their
    # relative links (which include placeholders) are checked there, not here.
    targets = [] if "templates" in path.parts else LINK_RE.findall(text)
    for target in targets:
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        file_part = target.split("#", 1)[0]
        if file_part and not (path.parent / file_part).exists():
            failures.append(f"{path}: broken relative link '{target}'")
    prose = strip_code(text)
    # Frontmatter is metadata, not prose: skip up to the closing delimiter.
    if prose.startswith("---"):
        end = prose.find("\n---")
        if end != -1:
            prose = prose[end:]
    for number, line in enumerate(prose.splitlines(), 1):
        if "\u2014" in line:  # em dash: repository style forbids it
            failures.append(f"{path}:{number}: em dash in prose; use commas or full sentences")
        for us, uk in US_SPELLINGS.items():
            if re.search(rf"\b{us}\b", line, flags=re.I):
                failures.append(
                    f"{path}:{number}: US spelling '{us}' in prose; use '{uk}' "
                    "(quote upstream identifiers in backticks to exempt them)"
                )


NEWS_TYPES = {
    "major": "boom",
    "feature": "sparkles",
    "bugfix": "bug",
    "doc": "memo",
    "removal": "wastebasket",
    "misc": "gear",
}
NEWS_NAME_RE = re.compile(r"^(\d{4})\.(major|feature|bugfix|doc|removal|misc)$")
NEWS_LINE_RE = re.compile(r"^:([a-z_]+): \[([^\]]+)\] (\S.*)$")


def check_news_fragments(failures: list[str]) -> int:
    """Each changes/ fragment is NNNN.<type> with ':emoji: [subject] text' (shortcode)."""
    count = 0
    seen: dict[str, str] = {}
    for path in sorted((ROOT / "changes").iterdir()):
        if path.name == ".keep" or not path.is_file():
            continue
        count += 1
        match = NEWS_NAME_RE.match(path.name)
        if not match:
            failures.append(
                f"{path}: news fragment name must be NNNN.<type> "
                f"({'|'.join(NEWS_TYPES)}), for example 0006.feature"
            )
            continue
        number, kind = match.groups()
        if number in seen:
            failures.append(f"{path}: duplicate news fragment number {number} (also {seen[number]})")
        seen[number] = path.name
        lines = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        if not lines:
            failures.append(f"{path}: news fragment is empty")
            continue
        line_match = NEWS_LINE_RE.match(lines[0].strip())
        if not line_match:
            failures.append(
                f"{path}: first line must be ':emoji: [subject] description' "
                "(emoji shortcode), for example ':sparkles: [Skills] Add …'"
            )
        elif line_match.group(1) != NEWS_TYPES[kind]:
            failures.append(
                f"{path}: emoji shortcode :{line_match.group(1)}: does not match type "
                f"'{kind}' (expected :{NEWS_TYPES[kind]}:)"
            )
        if "\u2014" in lines[0]:
            failures.append(f"{path}: em dash in news fragment; use commas or full sentences")
    return count


def main() -> int:
    failures: list[str] = []
    skill_files = sorted((ROOT / ".agents" / "skills").glob("*/SKILL.md"))
    if not skill_files:
        failures.append("no skills/*/SKILL.md found")
    for skill in skill_files:
        check_skill(skill, failures)
    md_files = sorted(ROOT.rglob("*.md"))
    # Reference extracts/templates are checked too.
    for md in md_files:
        if ".git" in md.parts:
            continue
        check_links_and_prose(md, failures)
    news_count = check_news_fragments(failures)
    # The skill-creator template is deliberately not a SKILL.md; ensure it parses.
    template = ROOT / ".agents" / "skills" / "skill-creator" / "templates" / "skill-template.md"
    if template.exists() and parse_frontmatter(template.read_text(encoding="utf-8")) is None:
        failures.append(f"{template}: template frontmatter does not parse")

    if failures:
        print(f"lint_skills: {len(failures)} failure(s):")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print(f"lint_skills: OK ({len(skill_files)} skills, {len(md_files)} Markdown files, {news_count} news fragments checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
