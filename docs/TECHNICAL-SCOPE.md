# Technical scope: CVE-2025-10263

## Current assessment

CVE-2025-10263 is associated with Arm erratum 4193794. Public descriptions concern ordering/completion behavior involving broadcast TLB invalidation (TLBI), DSB, and writes translated using invalidated TLB entries on affected Arm implementations.

The existence of this CPU erratum does not establish a usable privilege-escalation primitive on Nintendo Switch 2. Public discussion of a malicious guest escaping to a Xen hypervisor is a different security boundary and execution environment from an ordinary Horizon OS process reaching the Switch 2 kernel.

## Questions that must be answered

1. Is the Switch 2 CPU implementation affected by the exact erratum?
2. Which exception levels and translation regimes are affected?
3. What precise ordering and synchronization conditions are required?
4. Can an unprivileged process influence the relevant operations on the target platform?
5. Are the required instructions, mappings, and shared-memory conditions available?
6. Do the Switch 2 kernel, hypervisor, firmware, or SoC configuration mitigate the issue?
7. Can any result be reproduced without destabilizing or damaging the device?

Until these questions are answered with reliable evidence, Momentasecund remains a research hypothesis.

## Evidence classification

Use these labels in issues, notes, and future reports:

- **CONFIRMED:** reproduced on the stated hardware and firmware, with logs and independent review.
- **DOCUMENTED:** supported by an authoritative vendor or platform document.
- **HYPOTHESIS:** technically plausible but not demonstrated on the target.
- **UNKNOWN:** evidence is unavailable or inconclusive.
- **NOT APPLICABLE:** evidence shows the condition does not hold for the stated target.

## Firmware matrix

Create one record per exact firmware build. Do not combine versions into a single "supported" range unless each version has been tested.

Required fields:

- firmware version and build identifier;
- hardware model/revision, where known;
- source and date for any vulnerability applicability claim;
- mitigation evidence;
- test method and non-sensitive logs;
- result classification and reviewer.

## Safety and scope

This repository's initial build is documentation and status tooling only. It does not contain exploit payloads, kernel-write primitives, persistence mechanisms, or an installation procedure. Any future research must remain authorized, non-destructive, and evidence-led.
