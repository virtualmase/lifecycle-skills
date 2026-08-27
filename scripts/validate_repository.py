#!/usr/bin/env python3
"""Validate the public Lifecycle Skills repository without third-party packages."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from validate_evidence_ledger import validate_ledger

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_SKILLS = {"prototype", "builder", "sweeper", "grower", "maintainer", "ux-ui-cx-market-intelligence"}


def main() -> int:
    errors: list[str] = []
    try:
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Cannot read catalog.json: {exc}", file=sys.stderr)
        return 1

    if catalog.get("schema_version") != 1:
        errors.append("catalog.schema_version must equal 1")
    skills = catalog.get("skills")
    if not isinstance(skills, list) or not skills:
        errors.append("catalog.skills must be a non-empty array")
        skills = []

    catalog_ids: set[str] = set()
    for index, skill in enumerate(skills):
        item_path = f"catalog.skills[{index}]"
        if not isinstance(skill, dict):
            errors.append(f"{item_path} must be an object")
            continue
        skill_id = skill.get("id")
        if not isinstance(skill_id, str) or not skill_id:
            errors.append(f"{item_path}.id must be a non-empty string")
            continue
        if skill_id in catalog_ids:
            errors.append(f"{item_path}.id duplicates {skill_id}")
        catalog_ids.add(skill_id)
        for field in ("title", "summary", "path"):
            if not isinstance(skill.get(field), str) or not skill[field].strip():
                errors.append(f"{item_path}.{field} must be a non-empty string")
        entry_path = ROOT / str(skill.get("path", ""))
        if not entry_path.is_file():
            errors.append(f"{item_path}.path does not point to a file: {skill.get('path')}")
            continue
        content = entry_path.read_text(encoding="utf-8")
        if not content.startswith("---\n"):
            errors.append(f"{item_path}.path must begin with YAML frontmatter")
            continue
        frontmatter_end = content.find("\n---\n", 4)
        if frontmatter_end == -1:
            errors.append(f"{item_path}.path has unclosed YAML frontmatter")
            continue
        frontmatter = content[4:frontmatter_end]
        for field in ("name:", "description:"):
            if field not in frontmatter:
                errors.append(f"{item_path}.path frontmatter must contain {field[:-1]}")

    missing = REQUIRED_SKILLS - catalog_ids
    unexpected = catalog_ids - REQUIRED_SKILLS
    if missing:
        errors.append(f"catalog is missing required skills: {', '.join(sorted(missing))}")
    if unexpected:
        errors.append(f"catalog contains unexpected skills: {', '.join(sorted(unexpected))}")

    for file_name in ("README.md", "CONTRIBUTING.md", "SECURITY.md", "COMMUNITY.md", "CHANGELOG.md", "LICENSE"):
        if not (ROOT / file_name).is_file():
            errors.append(f"required repository file missing: {file_name}")

    try:
        ledger = json.loads((ROOT / "examples" / "valid-ux-research-ledger.json").read_text(encoding="utf-8"))
        ledger_errors, _ = validate_ledger(ledger)
        errors.extend(f"example ledger: {error}" for error in ledger_errors)
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"cannot validate bundled UX/UI/CX example: {exc}")

    if errors:
        print("Repository validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Repository validation passed: {len(catalog_ids)} catalogued skills and one validated UX/UI/CX example.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
