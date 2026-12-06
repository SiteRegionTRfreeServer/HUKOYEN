#!/usr/bin/env python3
"""Validate HUKOYEN research-evidence metadata; does not validate technical truth."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

CLASSIFICATIONS = {"CONFIRMED", "DOCUMENTED", "HYPOTHESIS", "UNKNOWN", "NOT_APPLICABLE", "NOT_DEMONSTRATED"}

def validate_document(data: Any) -> list[str]:
    if not isinstance(data, dict):
        return ["root must be a JSON object"]
    if data.get("schema_version") != 1:
        return ["schema_version must be 1"]
    sources, claims = data.get("sources"), data.get("claims")
    if not isinstance(sources, list) or not sources:
        return ["sources must be a non-empty array"]
    if not isinstance(claims, list) or not claims:
        return ["claims must be a non-empty array"]
    errors: list[str] = []
    source_ids: set[str] = set()
    for i, source in enumerate(sources):
        if not isinstance(source, dict):
            errors.append(f"sources[{i}] must be an object")
            continue
        for field in ("id", "title", "publisher", "source_type", "url"):
            if not isinstance(source.get(field), str) or not source[field].strip():
                errors.append(f"sources[{i}] requires non-empty {field}")
        sid = source.get("id")
        if isinstance(sid, str):
            if sid in source_ids:
                errors.append(f"duplicate source id: {sid}")
            source_ids.add(sid)
        url = source.get("url")
        if isinstance(url, str):
            parsed = urlparse(url)
            if parsed.scheme != "https" or not parsed.netloc:
                errors.append(f"sources[{i}].url must be an absolute HTTPS URL")
    claim_ids: set[str] = set()
    for i, claim in enumerate(claims):
        if not isinstance(claim, dict):
            errors.append(f"claims[{i}] must be an object")
            continue
        for field in ("id", "classification", "statement", "notes"):
            if not isinstance(claim.get(field), str) or not claim[field].strip():
                errors.append(f"claims[{i}] requires non-empty {field}")
        cid = claim.get("id")
        if isinstance(cid, str):
            if cid in claim_ids:
                errors.append(f"duplicate claim id: {cid}")
            claim_ids.add(cid)
        classification = claim.get("classification")
        if classification not in CLASSIFICATIONS:
            errors.append(f"claims[{i}] has invalid classification: {classification!r}")
        refs = claim.get("source_ids")
        if not isinstance(refs, list) or not refs:
            errors.append(f"claims[{i}].source_ids must be a non-empty array")
        else:
            for ref in refs:
                if ref not in source_ids:
                    errors.append(f"claims[{i}] references unknown source id: {ref}")
        if not isinstance(claim.get("target_evidence"), bool):
            errors.append(f"claims[{i}].target_evidence must be boolean")
        if classification == "CONFIRMED" and claim.get("target_evidence") is not True:
            errors.append(f"claims[{i}] cannot be CONFIRMED without target_evidence=true")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", default="research/cve-2025-10263-evidence.json")
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.file).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read evidence ledger: {exc}", file=sys.stderr)
        return 2
    errors = validate_document(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Research evidence ledger valid: {len(data['sources'])} source(s), {len(data['claims'])} claim(s)")
    print("NOTE: metadata validation only; source accuracy and claim truth require review.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
