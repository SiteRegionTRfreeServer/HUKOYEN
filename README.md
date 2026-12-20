# HUKOYEN

A Nintendo Switch 2 security-research project investigating whether CVE-2025-10263 is relevant to the platform and whether its documented CPU behavior has any applicable security impact.

HUKOYEN's long-term research goal is to investigate kernel privilege boundaries and evaluate compatibility with the kaiHEN homebrew environment across firmware versions.

**Project status:** IN DEVELOPMENT — research scaffold only. No working exploit, kernel privilege-escalation implementation, or official homebrew installation procedure is currently provided.

# KERNEL EXPLOIT

**Momentasecund** (Momentasec) is HUKOYEN's kernel-security research component. Version 0.2.0 includes an abstract TLBI/barrier event-trace validator and automated tests. It is a research harness only: it does not emulate Arm hardware, test a Switch 2, or implement a kernel exploit. Its initial research lead is CVE-2025-10263.

The Xen Project's XSA-493 advisory lists Cortex-A78C among affected CPU families. Public Switch 2 hardware research identifies the NVIDIA T239 as using Cortex-A78C cores, making the CPU-family overlap worth investigating. This does **not** prove that the Switch 2 silicon is affected in the relevant conditions, that Horizon OS exposes the same security boundary, or that a process can escalate to the Horizon kernel.

# IMPORTANT

**THIS EXPLOIT IS IN DEVELOPMENT, FOR NOW NO EXPLOITS OR HOMEBREW OFFICIAL PROCEDURE**

- No working exploit or proof of concept is included.
- No kernel escalation has been demonstrated.
- No firmware version is currently confirmed compatible.
- kaiHEN integration is a future research milestone, not a current feature.
- Do not use this repository as an installation guide.

## Project goals

1. Establish the exact technical scope of CVE-2025-10263 and the associated Arm CPU erratum.
2. Verify the T239 CPU-family and silicon applicability using reliable evidence.
3. Determine whether the documented Xen/Stage 2 impact has any equivalent security boundary on Horizon OS.
4. Maintain evidence-based firmware profiles rather than claiming universal compatibility.
5. Develop non-destructive research, documentation, and validation tooling.
6. Evaluate kaiHEN integration only after legitimate platform interfaces and compatibility requirements are established.

## Firmware compatibility

The project aims to investigate **all Nintendo Switch 2 firmware versions**, including future releases where practical. This is an objective, not a guarantee.

The canonical matrix is `firmware/matrix.json`. Every exact firmware build remains unverified until supported by reproducible evidence.

| Firmware scope | Status |
|---|---|
| 23.6.0 | Not verified |
| Other released versions | Not verified |
| Future versions | Research target; not guaranteed |

Only tested and independently reviewed results should ever be marked as supported. CI validates that a SUPPORTED entry includes required evidence metadata; it cannot independently verify the truth of a claim.

## Repository layout

- `docs/TECHNICAL-SCOPE.md` — CVE scope, hardware-family overlap, evidence ledger, and unresolved questions.
- `docs/MOMENTASECUND.md` — Momentasecund trace format, implementation limits, and next research gates.
- `docs/VALIDATION-PLAN.md` — staged evidence gates and firmware research discipline.
- `momentasecund/model.py` — abstract TLBI/barrier trace validator.
- `momentasecund/test_model.py` — automated tests for the trace validator.
- `firmware/matrix.json` — per-firmware research status.
- `tools/validate_firmware.py` — evidence-metadata validator.
- `tools/test_validate_firmware.py` — tests for validation rules.
- `tools/status.cpp` — harmless project-status utility.
- `CMakeLists.txt` — C++ build definition.
- `.github/workflows/ci.yml` — build and validation checks.

## EMULATOR
A switch 2 emulator is in development in this branch with horizonOS, to test kernel escalation

## First build

The CMake build compiles only the harmless project-status utility. It does **not** build, contain, or execute a kernel exploit.

GitHub Actions also validates the firmware matrix, runs evidence-validator tests, and tests Momentasecund's abstract trace checker. The Momentasecund tests validate synthetic event sequences only; they are not hardware or exploit tests.

To build locally:

```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
./build/hukoyen-status
python3 tools/validate_firmware.py
python3 -m unittest discover -s tools -p 'test_*.py' -v
python3 -m unittest discover -s momentasecund -p 'test_*.py' -v
```

## Research integrity

- Separate verified facts, hypotheses, unknowns, and claims not demonstrated.
- Cite primary vendor advisories and platform documentation.
- Do not infer Horizon exploitability from a Xen guest-to-hypervisor advisory.
- Record firmware, hardware revision, test conditions, and reproducibility for every future result.
- Do not publish claims of universal firmware support without evidence.

## License

No license has been declared yet. Until a license is added, all rights remain with the repository's copyright holder.
