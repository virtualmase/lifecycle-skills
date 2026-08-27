#!/usr/bin/env python3
"""Validate a bounded UX/UI/CX research ledger without fetching remote data."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

LEDGER_ID = re.compile(r"^UXR-\d{4}-\d{4}$")
SOURCE_ID = re.compile(r"^SRC-\d{3,}$")
OPPORTUNITY_ID = re.compile(r"^OPP-\d{3,}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FORBIDDEN_KEYS = {"secret", "password", "token", "api_key", "apikey", "credential", "credentials"}
STATUSES = {"draft", "proposed", "approved", "tested", "adopted", "rejected", "archived"}
SCORES = ("user_impact", "evidence_strength", "confidence", "effort", "reversibility", "risk")


def issue(errors: list[str], path: str, message: str) -> None:
    errors.append(f"{path}: {message}")


def required(value: Any, errors: list[str], path: str) -> None:
    if value is None or (isinstance(value, str) and not value.strip()):
        issue(errors, path, "is required")


def has_forbidden_key(value: Any, errors: list[str], path: str = "$") -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            if key.lower() in FORBIDDEN_KEYS:
                issue(errors, f"{path}.{key}", "forbidden sensitive-data field")
            has_forbidden_key(child, errors, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            has_forbidden_key(child, errors, f"{path}[{index}]")


def validate_score(opportunity: dict[str, Any], score: str, errors: list[str], path: str) -> None:
    value = opportunity.get(score)
    if not isinstance(value, int) or isinstance(value, bool) or not 1 <= value <= 5:
        issue(errors, f"{path}.{score}", "must be an integer from 1 to 5")


def validate_ledger(ledger: Any) -> tuple[list[str], list[tuple[int, str]]]:
    errors: list[str] = []
    priorities: list[tuple[int, str]] = []
    if not isinstance(ledger, dict):
        return ["$: ledger must be a JSON object"], priorities

    has_forbidden_key(ledger, errors)
    if ledger.get("schema_version") != 1:
        issue(errors, "$.schema_version", "must equal 1")
    if not isinstance(ledger.get("research_id"), str) or not LEDGER_ID.fullmatch(ledger["research_id"]):
        issue(errors, "$.research_id", "must match UXR-YYYY-NNNN")
    required(ledger.get("property"), errors, "$.property")
    review_date = ledger.get("review_date")
    if not isinstance(review_date, str) or not DATE.fullmatch(review_date):
        issue(errors, "$.review_date", "must use YYYY-MM-DD")

    sources = ledger.get("sources")
    if not isinstance(sources, list) or not sources:
        issue(errors, "$.sources", "must be a non-empty array")
        sources = []
    source_ids: set[str] = set()
    for index, source in enumerate(sources):
        path = f"$.sources[{index}]"
        if not isinstance(source, dict):
            issue(errors, path, "must be an object")
            continue
        source_id = source.get("id")
        if not isinstance(source_id, str) or not SOURCE_ID.fullmatch(source_id):
            issue(errors, f"{path}.id", "must match SRC-NNN")
        elif source_id in source_ids:
            issue(errors, f"{path}.id", f"duplicates source {source_id}")
        else:
            source_ids.add(source_id)
        tier = source.get("tier")
        if not isinstance(tier, int) or isinstance(tier, bool) or not 1 <= tier <= 5:
            issue(errors, f"{path}.tier", "must be an integer from 1 to 5")
        for field in ("locator", "accessed_on", "question", "observation", "limitations"):
            required(source.get(field), errors, f"{path}.{field}")
        accessed_on = source.get("accessed_on")
        if isinstance(accessed_on, str) and not DATE.fullmatch(accessed_on):
            issue(errors, f"{path}.accessed_on", "must use YYYY-MM-DD")

    opportunities = ledger.get("opportunities")
    if not isinstance(opportunities, list) or not opportunities:
        issue(errors, "$.opportunities", "must be a non-empty array")
        opportunities = []
    opportunity_ids: set[str] = set()
    for index, opportunity in enumerate(opportunities):
        path = f"$.opportunities[{index}]"
        if not isinstance(opportunity, dict):
            issue(errors, path, "must be an object")
            continue
        opportunity_id = opportunity.get("id")
        if not isinstance(opportunity_id, str) or not OPPORTUNITY_ID.fullmatch(opportunity_id):
            issue(errors, f"{path}.id", "must match OPP-NNN")
        elif opportunity_id in opportunity_ids:
            issue(errors, f"{path}.id", f"duplicates opportunity {opportunity_id}")
        else:
            opportunity_ids.add(opportunity_id)
        for field in ("hypothesis", "primary_metric", "guardrail_metric", "owner"):
            required(opportunity.get(field), errors, f"{path}.{field}")
        status = opportunity.get("status")
        if status not in STATUSES:
            issue(errors, f"{path}.status", f"must be one of {', '.join(sorted(STATUSES))}")
        linked_sources = opportunity.get("source_ids")
        if not isinstance(linked_sources, list) or not linked_sources:
            issue(errors, f"{path}.source_ids", "must be a non-empty array")
        else:
            for source_id in linked_sources:
                if source_id not in source_ids:
                    issue(errors, f"{path}.source_ids", f"references unknown source {source_id}")
        for score in SCORES:
            validate_score(opportunity, score, errors, path)
        if all(isinstance(opportunity.get(score), int) and not isinstance(opportunity.get(score), bool) for score in SCORES):
            routing_score = (
                opportunity["user_impact"]
                + opportunity["evidence_strength"]
                + opportunity["confidence"]
                + opportunity["reversibility"]
                - opportunity["effort"]
                - opportunity["risk"]
            )
            priorities.append((routing_score, str(opportunity.get("id", f"item-{index + 1}"))))
    return errors, sorted(priorities, reverse=True)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate_evidence_ledger.py <ledger.json>", file=sys.stderr)
        return 2
    ledger_path = Path(sys.argv[1])
    try:
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"Ledger not found: {ledger_path}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"Invalid JSON: {exc}", file=sys.stderr)
        return 1

    errors, priorities = validate_ledger(ledger)
    if errors:
        print("Evidence-ledger validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Evidence-ledger validation passed: {ledger['research_id']} ({len(ledger['sources'])} sources; {len(ledger['opportunities'])} opportunities).")
    if priorities:
        print("Discussion-aid ordering (not an approval decision):")
        for score, opportunity_id in priorities:
            print(f"- {opportunity_id}: {score}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
