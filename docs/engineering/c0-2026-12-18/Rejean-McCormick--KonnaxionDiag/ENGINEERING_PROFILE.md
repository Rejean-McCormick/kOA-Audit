# Rejean-McCormick/KonnaxionDiag

- Profil genere : 2026-12-18T02:09:24.739620+00:00
- SHA-256 du rapport original : `f535ee4c59db6ac205750f780c03112865a8df6634dd9a43958728bcd4a46d3f`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **143** files in the active engineering surface
- **92** active source files
- **76** production source files
- **16** test source files
- **17** active documentation files
- **8,109** production nonblank physical source lines
- **883** test nonblank physical source lines
- **13** schema-related files
- **5** probable HTTP route declarations *(medium-confidence framework scan)*
- **61** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 8,992 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `profiles` | 47 | 47 | 0 | 5,692 |
| `diagcore` | 19 | 19 | 0 | 1,487 |
| `tests` | 16 | 16 | 0 | 883 |
| `assurance` | 11 | 5 | 0 | 534 |
| `scripts` | 3 | 3 | 0 | 211 |
| `tools` | 3 | 1 | 0 | 183 |
| `(root)` | 19 | 1 | 5 | 2 |
| `docs` | 11 | 0 | 11 | 0 |
| `schemas` | 9 | 0 | 0 | 0 |
| `attestations` | 3 | 0 | 0 | 0 |
| `codex` | 2 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **457**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **64**
- Maximum CCN: **440**
- Functions with CCN > 15: **90**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **61** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Browser/E2E testing** — configured/detected via `tests/test_release_all_playwright_skip.py`
- **Machine-readable schemas** — configured/detected via `schemas/attestation.schema.json`, `schemas/campaign-summary.schema.json`, `schemas/detached-signature.schema.json` (+6 more)

## Analysis Scope

- Active surface: **143** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **12**

## Measurement Notes

- Generated: `2026-12-18T02:09:24.615571+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
