# HUKOYEN validation plan

## Purpose

This plan defines the evidence gates for evaluating the CVE-2025-10263 research hypothesis on Nintendo Switch 2. It is a research and documentation plan, not an exploit-development or device-modification guide.

## Gate 0 — source and claim review

- [ ] Preserve the Xen XSA-493 advisory and Arm Security Bulletin 112137 as primary references.
- [ ] Record the exact wording and affected CPU configurations from each primary source.
- [ ] Keep secondary T239 identification separate from Nintendo's official public specifications.
- [ ] Record publication date, retrieval date, publisher, and the precise claim supported by each source.
- [ ] Do not infer Switch 2 vulnerability from a CPU-family name alone.

Exit criterion: every statement in the evidence ledger has a source and an explicit confidence classification.

## Gate 1 — target identity (documentation only)

- [ ] Identify what public, non-invasive documentation establishes about the T239 CPU complex.
- [ ] Distinguish CPU family, core revision, silicon stepping, and retail-device revision.
- [ ] Mark unavailable identifiers as UNKNOWN; do not infer them from firmware version.
- [ ] Record the limits of public evidence.

Exit criterion: target identity claims are traceable to primary or clearly labeled secondary sources. No target silicon claim is upgraded to CONFIRMED without direct evidence.

## Gate 2 — architectural applicability

- [ ] Map the advisory's stated translation regime and privilege boundary at a conceptual level.
- [ ] Compare those conditions with publicly documented Horizon OS architecture.
- [ ] List required preconditions separately from observed facts.
- [ ] Identify mitigations and missing platform details.
- [ ] Keep Xen guest-to-Stage-2 impact distinct from any hypothetical Horizon process-to-kernel impact.

Exit criterion: a reviewer can see which preconditions are documented, unknown, or contradicted. No exploitability conclusion is inferred from analogy.

## Gate 3 — research harness quality

- [ ] Keep Momentasecund traces explicitly labeled as synthetic unless produced by an authorized, reproducible observation.
- [ ] Preserve input traces and tool versions for every test result.
- [ ] Test malformed traces, duplicate identifiers, unmatched completion events, and scope separation.
- [ ] State that passing a synthetic trace validates only the model's declared rules.
- [ ] Require independent review before changing any claim classification.

Exit criterion: CI passes and the limitations of the abstract model remain visible in CLI output and documentation.

## Gate 4 — firmware evidence discipline

Every exact firmware build remains NOT_VERIFIED until evidence is recorded. A firmware version alone is not evidence of compatibility.

A future record must include:
- exact version and build identifier;
- hardware model and revision, if known;
- date and a non-destructive test description;
- reviewer;
- source-linked observations and reproducible logs;
- explicit limitations and any negative results.

Never mark a firmware SUPPORTED solely because the validator accepts its metadata. Human technical review is mandatory.

## Current target tracking

| Firmware | Status | Notes |
|---|---|---|
| 23.5.0 | NOT_VERIFIED | No reproducible target-device evidence recorded. |
| 23.6.0 | NOT_VERIFIED | Tracked as a research target; no compatibility result recorded. |

## Non-goals

This plan does not implement a kernel exploit, privilege-escalation primitive, payload, persistence mechanism, firmware bypass, or homebrew installation workflow. It does not authorize testing on devices or software the researcher does not own or have permission to assess.
