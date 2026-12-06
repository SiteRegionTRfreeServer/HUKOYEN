# HUKOYEN

A switch 2 exploit provides kernel escalation and kaihen for all firmware version, using CVE-2025-10263

HUKOYEN is an experimental Nintendo Switch 2 security-research project. The long-term goal is to investigate kernel privilege escalation and evaluate compatibility with the kaiHEN homebrew environment across firmware versions.

**Project status:** IN DEVELOPMENT — research scaffold only. No working exploit, kernel privilege-escalation implementation, or official homebrew installation procedure is currently provided.

# KERNEL EXPLOIT

Use **Momentasecund** (Momentasec), a planned kernel-exploit research component based on CVE-2025-10263 that investigates whether kernel privileges could be obtained through a kernel privilege-escalation path.

This is the project's research objective, **not a demonstrated capability**. CVE-2025-10263 alone does not prove that an exploit against Nintendo Switch 2 or Horizon OS is possible. Its applicability to the Switch 2 SoC, execution context, firmware builds, and mitigations must be established experimentally and from authoritative technical documentation before any exploitability claim can be made.

# IMPORTANT

**THIS EXPLOIT IS IN DEVELOPMENT, FOR NOW NO EXPLOITS OR HOMEBREW OFFICIAL PROCEDURE**

- No working exploit or proof of concept is included.
- No kernel escalation has been demonstrated.
- No firmware version is currently confirmed compatible.
- kaiHEN integration is a future research milestone, not a current feature.
- Do not use this repository as an installation guide.

## Project goals

1. Establish the exact technical scope of CVE-2025-10263 and the associated Arm erratum.
2. Determine whether the affected CPU implementation and relevant execution regime apply to the Switch 2 hardware.
3. Maintain evidence-based firmware profiles rather than claiming universal compatibility.
4. Develop non-destructive research and validation tooling.
5. Evaluate kaiHEN integration only after a legitimate, documented platform interface and compatibility requirements are established.

## Firmware compatibility

The project aims to investigate **all Nintendo Switch 2 firmware versions**, including future releases where practical. This is an objective, not a guarantee. Each firmware version may differ in kernel behavior, mitigations, memory layout, boot chain, and relevant services.

| Firmware scope | Status |
|---|---|
| 23.5.0 | Not verified |
| Other released versions | Not verified |
| Future versions | Research target; not guaranteed |

Only tested and independently reproducible results should ever be marked as supported.

## Repository layout

- `docs/TECHNICAL-SCOPE.md` — vulnerability scope, assumptions, and evidence requirements.
- `tools/status.cpp` — harmless project-status utility used to verify the build pipeline.
- `CMakeLists.txt` — build definition for the status utility.
- `.github/workflows/ci.yml` — automated build and documentation checks.

## First build

The initial CI build compiles only the harmless project-status utility. It does **not** build, contain, or execute a kernel exploit. The build exists to validate the repository's toolchain and CI pipeline while exploitability research remains separate.

To build locally:

```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
./build/hukoyen-status
```

## Research integrity

- Separate verified facts, hypotheses, and unknowns.
- Cite primary vendor advisories and platform documentation.
- Never infer Switch 2 exploitability solely from a CPU vulnerability affecting a related processor.
- Record firmware, hardware revision, test conditions, and reproducibility for every future result.
- Do not publish claims of universal firmware support without evidence.

## License

No license has been declared yet. Until a license is added, all rights remain with the repository's copyright holder.
