# Technical scope: CVE-2025-10263

## Current assessment

CVE-2025-10263 describes an Arm hardware erratum: a broadcast TLB invalidation (TLBI) on one processing element may complete before affected stores from another processing element are globally observed. The affected TLB entries are still invalidated correctly; the advisory states that the issue affects completion of certain writes, not reads.

The public Xen Security Advisory XSA-493 (9 June 2026) lists Cortex-A78C among the affected CPU families. Linux arm64 errata tracking identifies Arm erratum 4193794 with Cortex-A78C. Public Switch 2 hardware research identifies the NVIDIA T239 CPU complex as eight Cortex-A78C cores. Nintendo's public specification, however, only identifies a custom NVIDIA processor and does not publish this CPU microarchitecture.

**Assessment:** there is a credible documented CPU-family overlap, but the exact Switch 2 silicon stepping, implementation details, erratum manifestation, and Horizon OS exposure have not been independently verified by this project.

## What the public advisory actually demonstrates

XSA-493 describes an impact in a specific security boundary: a malicious guest may write to memory after Xen has changed Stage 2 permissions, potentially escalating guest privileges to the Xen hypervisor. The advisory scopes vulnerable systems to Xen on Arm and states that multi-core configurations are affected.

That is not equivalent to an ordinary Horizon OS process escalating to the Switch 2 kernel. A shared CPU erratum does not establish that Horizon exposes the same translation regime, privilege boundary, instruction sequence, or exploitable conditions. No Horizon kernel escalation is demonstrated here.

## Evidence ledger

| Claim | Classification | Basis |
|---|---|---|
| CVE-2025-10263 concerns TLBI completion versus global observation of affected stores | DOCUMENTED | Xen XSA-493 |
| Cortex-A78C is listed among affected CPU families | DOCUMENTED | Xen XSA-493 |
| Arm erratum 4193794 is associated with Cortex-A78C | DOCUMENTED | Linux arm64 errata tracking |
| Public Switch 2 T239 research identifies eight Cortex-A78C cores | DOCUMENTED (secondary source) | Switchbrew T239 hardware page |
| Nintendo publicly confirms the exact CPU core type | UNKNOWN | Nintendo public spec says custom NVIDIA processor only |
| Switch 2 silicon stepping is affected in the relevant operating conditions | UNKNOWN | No target silicon evidence in this repository |
| Horizon OS permits a process to reach the required privilege/translation boundary | UNKNOWN | No evidence |
| CVE-2025-10263 provides Horizon kernel privilege escalation | NOT DEMONSTRATED | No exploit or reproducible target result |

## Questions that remain

1. What exact Cortex-A78C revision and silicon stepping are present in retail T239 devices?
2. Does that implementation exhibit the erratum under the precise multi-core and memory-ordering conditions in the advisory?
3. Which translation regime and exception level would be involved on Switch 2?
4. Does Horizon OS expose any relevant operation across a process-to-kernel boundary, or is the documented Stage 2/Xen scenario inapplicable?
5. What platform mitigations or architectural configuration prevent the condition?
6. Can any future observation be reproduced non-destructively and independently?

Until these questions are answered with reliable evidence, Momentasecund remains a research hypothesis. This document does not provide an exploit procedure.

## Evidence classification

Use these labels in issues, notes, and future reports:

- **CONFIRMED:** reproduced on the stated hardware and firmware, with logs and independent review.
- **DOCUMENTED:** supported by an authoritative vendor or platform document.
- **HYPOTHESIS:** technically plausible but not demonstrated on the target.
- **UNKNOWN:** evidence is unavailable or inconclusive.
- **NOT APPLICABLE:** evidence shows the condition does not hold for the stated target.
- **NOT DEMONSTRATED:** no working target result has been produced.

## Firmware matrix

Create one record per exact firmware build. Do not combine versions into a single "supported" range unless each version has been tested. The canonical tracker is `firmware/matrix.json`; `tools/validate_firmware.py` rejects a SUPPORTED claim unless required test metadata and evidence records are present.

Required fields for a supported record:

- exact firmware version and build identifier;
- hardware model/revision;
- test date, method, and reviewer;
- evidence records with a title, HTTPS source, and summary;
- reproducible, non-sensitive logs and mitigation observations where available.

The validator checks evidence metadata; it cannot establish that evidence is truthful or technically sufficient. Human review remains mandatory.

## Primary and secondary references

- Xen Project, [XSA-493 / CVE-2025-10263](https://xenbits.xen.org/xsa/advisory-493.html) — issue conditions, impact, affected CPU families, and Xen-specific scope.
- Linux arm64 errata discussion, [Arm TLBI errata mitigation](https://lists.infradead.org/pipermail/linux-arm-kernel/2026-June/1137535.html) — CPU erratum mapping and mitigation discussion.
- Switchbrew, [Switch 2: Tegra T239](https://switchbrew.org/wiki/Switch_2%3A_Tegra_T239) — secondary hardware research identifying the T239 CPU cores.
- Nintendo, [Switch 2 technical specifications](https://www.nintendo.com/us/gaming-systems/switch-2/tech-specs/) — official specification, which describes a custom NVIDIA processor without naming the CPU core type.

## Safety and scope

This repository's initial build is documentation, status, and evidence-validation tooling only. It does not contain exploit payloads, kernel-write primitives, persistence mechanisms, or an installation procedure. Any future research must remain authorized, non-destructive, and evidence-led.
