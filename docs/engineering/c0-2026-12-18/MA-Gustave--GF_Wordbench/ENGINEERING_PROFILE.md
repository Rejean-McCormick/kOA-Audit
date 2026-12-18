# MA-Gustave/GF_Wordbench

- Profil genere : 2026-12-18T02:07:04.118397+00:00
- SHA-256 du rapport original : `b38acc6d70478574c3c4a86b01518ac0cbd5a3606693db05b98feaeadb43d382`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **2,015** files in the active engineering surface
- **426** active source files
- **252** production source files
- **174** test source files
- **594** active documentation files
- **127,418** production nonblank physical source lines
- **65,336** test nonblank physical source lines
- **4** migration-related files
- **23** schema-related files
- **2,464** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 191,715 |
| PowerShell | 1,018 |
| Shell | 21 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 230 | 229 | 0 | 121,773 |
| `tests` | 173 | 173 | 0 | 65,299 |
| `scripts` | 6 | 6 | 0 | 2,587 |
| `tools` | 29 | 12 | 2 | 2,077 |
| `(root)` | 44 | 6 | 18 | 1,018 |
| `pilots` | 1,346 | 0 | 400 | 0 |
| `docs` | 153 | 0 | 153 | 0 |
| `templates` | 23 | 0 | 21 | 0 |
| `.github` | 4 | 0 | 0 | 0 |
| `validation` | 4 | 0 | 0 | 0 |
| `profiles` | 2 | 0 | 0 | 0 |
| `evidence` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **9,897**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **15**
- Maximum CCN: **408**
- Functions with CCN > 15: **481**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **2,464** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/ADR-0001-SINGLE-ACTIVE-LANGUAGE.md`, `docs/decisions/ADR-0002-GF-AS-EXECUTION-ENGINE.md`, `docs/decisions/ADR-0003-SEPARATE-SCAN-AND-COMPILE.md` (+13 more)
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/quality.yml`, `.github/workflows/real_gf.yml`, `.github/workflows/release.yml` (+1 more)
- **Linting** — configured/detected via `pyproject.toml`
- **Machine-readable schemas** — configured/detected via `src/gf_wordbench/reporting/schemas/__init__.py`, `src/gf_wordbench/reporting/schemas/compatibility.py`, `src/gf_wordbench/reporting/schemas/manifest_v1.py` (+11 more)
- **Static typing** — configured/detected via `pyproject.toml`

## Analysis Scope

- Active surface: **2,015** files
- Excluded `local-ignore`: **80,586** files
- Pruned dependency/cache/generated directories: **216**

## Measurement Notes

- Generated: `2026-12-18T02:07:01.653466+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
