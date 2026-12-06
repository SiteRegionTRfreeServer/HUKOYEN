# Momentasecund — research component

## Current implementation

Momentasecund 0.1.0 is an abstract event-trace validator. It accepts a JSON trace and checks that a declared broadcast invalidation is followed by a matching completion event before a translation-use event in the same abstract scope. It also checks schema consistency and duplicate event identifiers.

This is a research harness, not an exploit. It does not execute Arm instructions, emulate a Cortex-A78C, access a Switch 2, inspect Horizon OS, test CVE-2025-10263 on hardware, provide kernel primitives, or establish firmware compatibility or kaiHEN support.

## Trace format

A trace is a JSON object with schema_version set to 1 and an ordered events array. Each event has a unique id, actor, op, and abstract scope. Supported operations: STORE, TLBI_BROADCAST, DSB_COMPLETE, TRANSLATION_USE, STORE_VISIBLE.

Example JSON:

    {
      "schema_version": 1,
      "events": [
        {"id": "invalidate-1", "actor": "PE0", "op": "TLBI_BROADCAST", "scope": "ASID7"},
        {"id": "complete-1", "actor": "PE0", "op": "DSB_COMPLETE", "scope": "ASID7"},
        {"id": "use-1", "actor": "PE1", "op": "TRANSLATION_USE", "scope": "ASID7"}
      ]
    }

Run: python3 momentasecund/model.py path/to/trace.json
Run tests: python3 -m unittest discover -s momentasecund -p 'test_*.py' -v

## Interpretation limits

The validator checks only the ordering encoded in the input file; it does not prove that the trace corresponds to actual Arm architectural behavior. A passing trace means only that the supplied abstract sequence satisfies this tool schema and ordering rule. Hardware conclusions require authoritative architecture documentation and reproducible, authorized measurements on identified hardware revisions.

## Next research gates

1. Review the event vocabulary against primary Arm documentation.
2. Add source-linked trace provenance and test metadata.
3. Keep hardware observations separate from synthetic fixtures.
4. Require independent review before changing platform or firmware status.
5. Reassess Horizon OS applicability separately from the Xen Stage 2 scenario in XSA-493.

No kernel exploit has been demonstrated. Momentasecund is currently a trace-validation component only.
