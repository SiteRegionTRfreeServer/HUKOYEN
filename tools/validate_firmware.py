#!/usr/bin/env python3
"""Validate HUKOYEN firmware claims; never infer support from missing data."""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any

ALLOWED = {"NOT_VERIFIED", "UNDER_REVIEW", "NOT_APPLICABLE", "SUPPORTED"}
REQUIRED_FOR_SUPPORT = ("build_id", "hardware", "test_date", "test_method", "reviewer")


def validate_record(record: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    version = record.get("version", "<unknown>")
    status = record.get("status")
    if status not in ALLOWED:
        return [f"{version}: invalid status {status!r}"]

    if status == "SUPPORTED":
        for field in REQUIRED_FOR_SUPPORT:
            if not isinstance(record.get(field), str) or not record[field].strip():
                errors.append(f"{version}: SUPPORTED requires non-empty {field}")

        test_date = record.get("test_date")
        if isinstance(test_date, str) and test_date.strip():
            try:
                date.fromisoformat(test_date)
            except ValueError:
                errors.append(f"{version}: test_date must use YYYY-MM-DD")

        evidence = record.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            errors.append(f"{version}: SUPPORTED requires at least one evidence record")
        else:
            for index, item in enumerate(evidence):
                if not isinstance(item, dict):
                    errors.append(f"{version}: evidence[{index}] must be an object")
                    continue
                for field in ("title", "source", "summary"):
                    if not isinstance(item.get(field), str) or not item[field].strip():
                        errors.append(f"{version}: evidence[{index}] requires {field}")
                source = item.get("source")
                if isinstance(source, str) and source and not re.match(r"^https://", source):
                    errors.append(f"{version}: evidence[{index}].source must be an HTTPS URL")

    return errors


def validate_document(document: Any) -> list[str]:
    if not isinstance(document, dict):
        return ["root must be a JSON object"]
    records = document.get("firmware")
    if not isinstance(records, list) or not records:
        return ["firmware must be a non-empty array"]
    errors: list[str] = []
    seen: set[str] = set()
    for record in records:
        if not isinstance(record, dict):
            errors.append("each firmware entry must be an object")
            continue
        version = record.get("version")
        if not isinstance(version, str) or not version.strip():
            errors.append("each firmware entry requires a version")
            continue
        if version in seen:
            errors.append(f"{version}: duplicate firmware version")
        seen.add(version)
        errors.extend(validate_record(record))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", default="firmware/matrix.json")
    args = parser.parse_args()
    path = Path(args.file)
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read {path}: {exc}", file=sys.stderr)
        return 2

    errors = validate_document(document)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Firmware matrix valid: {len(document['firmware'])} record(s)")
    for record in document["firmware"]:
        print(f"  {record['version']}: {record['status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
