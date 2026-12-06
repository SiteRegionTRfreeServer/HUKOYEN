#!/usr/bin/env python3
"""Validate abstract TLBI/barrier event traces; not an Arm emulator or exploit."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from typing import Any

ALLOWED_OPS = {"STORE", "TLBI_BROADCAST", "DSB_COMPLETE", "TRANSLATION_USE", "STORE_VISIBLE"}
REQUIRED_EVENT_FIELDS = ("id", "actor", "op", "scope")

def validate_trace(document: Any) -> list[str]:
    if not isinstance(document, dict):
        return ["root must be a JSON object"]
    if document.get("schema_version") != 1:
        return ["schema_version must be 1"]
    events = document.get("events")
    if not isinstance(events, list) or not events:
        return ["events must be a non-empty array"]
    errors: list[str] = []
    seen: set[str] = set()
    normalized: list[dict[str, str]] = []
    for index, event in enumerate(events):
        if not isinstance(event, dict):
            errors.append(f"events[{index}] must be an object")
            continue
        valid = True
        for field in REQUIRED_EVENT_FIELDS:
            value = event.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"events[{index}] requires non-empty {field}")
                valid = False
        if not valid:
            continue
        if event["id"] in seen:
            errors.append(f"duplicate event id: {event['id']}")
        seen.add(event["id"])
        if event["op"] not in ALLOWED_OPS:
            errors.append(f"events[{index}] has unsupported op: {event['op']}")
            continue
        normalized.append(event)
    # Checks only the ordering asserted by the supplied abstract trace.
    pending: dict[str, str] = {}
    for event in normalized:
        scope, op = event["scope"], event["op"]
        if op == "TLBI_BROADCAST":
            pending[scope] = event["id"]
        elif op == "DSB_COMPLETE":
            pending.pop(scope, None)
        elif op == "TRANSLATION_USE" and scope in pending:
            errors.append(f"{event['id']}: TRANSLATION_USE occurs before DSB_COMPLETE for TLBI_BROADCAST {pending[scope]} in scope {scope}")
    for scope, event_id in pending.items():
        errors.append(f"{event_id}: TLBI_BROADCAST in scope {scope} has no later DSB_COMPLETE")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path, help="JSON file containing an abstract event trace")
    args = parser.parse_args()
    try:
        document = json.loads(args.trace.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read trace: {exc}", file=sys.stderr)
        return 2
    errors = validate_trace(document)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Momentasecund trace valid: {len(document['events'])} event(s)")
    print("NOTE: abstract trace validation only; no hardware behavior was tested.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
