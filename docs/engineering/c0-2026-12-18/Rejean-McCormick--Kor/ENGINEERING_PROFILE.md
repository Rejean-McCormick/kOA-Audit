# Rejean-McCormick/Kor

- Profil genere : 2026-12-18T02:09:37.400244+00:00
- SHA-256 du rapport original : `ade25a8320439edfdcf752df8760f632bb6abd7b4f9bbb19e0c91a85e805057e`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **350** files in the active engineering surface
- **63** active source files
- **50** production source files
- **13** test source files
- **134** active documentation files
- **5,999** production nonblank physical source lines
- **759** test nonblank physical source lines
- **60** schema-related files
- **39** probable HTTP route declarations *(medium-confidence framework scan)*
- **60** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Kotlin | 3,965 |
| Python | 2,793 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `android` | 50 | 23 | 0 | 3,965 |
| `src` | 22 | 16 | 5 | 1,236 |
| `tests` | 24 | 8 | 0 | 539 |
| `tools` | 9 | 4 | 1 | 460 |
| `scripts` | 10 | 10 | 0 | 291 |
| `deployments` | 10 | 2 | 1 | 267 |
| `docs` | 68 | 0 | 68 | 0 |
| `profiles` | 59 | 0 | 1 | 0 |
| `(root)` | 30 | 0 | 13 | 0 |
| `adr` | 22 | 0 | 22 | 0 |
| `evidence` | 17 | 0 | 12 | 0 |
| `schemas` | 13 | 0 | 0 | 0 |
| `protocol` | 10 | 0 | 10 | 0 |
| `brand` | 2 | 0 | 1 | 0 |
| `openapi` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **519**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **19**
- Maximum CCN: **203**
- Functions with CCN > 15: **37**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **60** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `adr/0001-mobile-layer-not-second-work-engine.md`, `adr/0002-native-android-play.md`, `adr/0003-server-side-semantik.md` (+19 more)
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Containerization** — configured/detected via `Dockerfile`
- **Machine-readable schemas** — configured/detected via `schemas/kor-delivery-receipt.schema.json`, `schemas/korio-email-artifact.schema.json`, `schemas/korio.schema.json` (+10 more)

## Analysis Scope

- Active surface: **350** files
- Excluded `local-ignore`: **1** files
- Excluded `private-local`: **2** files
- Excluded `snapshot-noise`: **97** files
- Pruned dependency/cache/generated directories: **8**

## Measurement Notes

- Generated: `2026-12-18T02:09:36.990808+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
