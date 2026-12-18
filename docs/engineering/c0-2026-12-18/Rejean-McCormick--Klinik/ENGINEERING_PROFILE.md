# Rejean-McCormick/Klinik

- Profil genere : 2026-12-18T13:08:23.865717+00:00
- SHA-256 du rapport original : `4fc8c0fe7bf64dd1ebb8957b702d07e9dfc853b42a69faf27a875dc571322ce6`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **742** files in the active engineering surface
- **449** active source files
- **414** production source files
- **35** test source files
- **106** active documentation files
- **47,760** production nonblank physical source lines
- **3,354** test nonblank physical source lines
- **4** schema-related files
- **95** probable HTTP route declarations *(medium-confidence framework scan)*
- **202** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 36,612 |
| Python | 12,456 |
| CSS | 1,118 |
| HTML | 750 |
| PowerShell | 178 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `backend` | 194 | 180 | 0 | 25,237 |
| `frontend` | 139 | 135 | 0 | 19,104 |
| `tests` | 35 | 35 | 0 | 3,354 |
| `scripts` | 17 | 16 | 1 | 1,810 |
| `tools` | 14 | 12 | 0 | 1,059 |
| `Klinik-Visite-Studio` | 18 | 13 | 1 | 242 |
| `Klinik-Grande-Visite-MP4` | 55 | 28 | 1 | 147 |
| `(root)` | 26 | 3 | 12 | 115 |
| `Klinik-Grande-Visite` | 56 | 27 | 1 | 46 |
| `docs` | 65 | 0 | 65 | 0 |
| `preuves-2.5` | 41 | 0 | 12 | 0 |
| `preuves-2.8` | 25 | 0 | 4 | 0 |
| `preuves-2.7` | 23 | 0 | 4 | 0 |
| `examples` | 15 | 0 | 1 | 0 |
| `preuves-2.6` | 8 | 0 | 3 | 0 |

## Complexity

- Functions analyzed by Lizard: **2,507**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **22**
- Maximum CCN: **521**
- Functions with CCN > 15: **190**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **202** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `backend/pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Containerization** — configured/detected via `backend/Dockerfile`, `deploy/docker-compose.yml`

## Analysis Scope

- Active surface: **742** files
- Excluded `diagnostic-evidence`: **78** files
- Excluded `local-ignore`: **3** files
- Excluded `private-local`: **2** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T13:08:23.703835+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
