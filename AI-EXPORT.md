# kOA-Audit — private AI evidence ZIP

The ZIP assembles structured, traceable reports for AI-assisted review after an audit campaign. It is independent of the public Graph projection and never pushes or uploads anything.

## Use
From the audit checkout:
```powershell
.\EXPORT-IA.ps1 -Campaign "$env:LOCALAPPDATA\kOA-Audit-Extended\campaign-20261222-152538-19672" -Baseline "$env:LOCALAPPDATA\kOA-Audit-Extended\campaign-20261222-125928-6864"
```
Add `-EvidenceDirs @(path1,path2)` for separate test evidence. The default output is a new ZIP under Downloads. The anomaly register is loaded if present. For CLI options run `py -3 -m koa_audit.campaign ai-export --help`.

The module does not execute target code or rerun the audit. Existing report hashes are checked before projection; missing or incompatible reports appear as evidence gaps. Test evidence directories can contain results.json, pytest.xml, historical-blockers.json, and unittest console logs. Test results are separate from campaign observations; they are not automatically proven to correspond to the same source commit.

## Content
- START-HERE.md: AI reader guidance
- manifest.json: schema, SHA-256 of every exported member, original input hashes where available, gaps
- current/ and optional baseline/: report, campaign metadata, observations, projected per-repository reports and capture manifests
- comparison.json: scope and rule comparability, counts and stable observation-ID differences
- decisions/register.json: current anomaly decisions and hashes of rationale/evidence
- test-evidence/: actual recognized test results and blocked historical cases

The archive deliberately does not include source snapshots, arbitrary raw logs, free-text diagnostics, secrets or rationale. Original private reports remain on the operator machine. For code-level fixes, supply a separate reviewed SmartDump or selected source files through the appropriate channel. The ZIP still includes private repository names, relative paths, dependency identities, diagnostic codes and test identities. Review before sharing. This is not guaranteed anonymization. A missing tool, report or axis never means that it passed.

No certification, automatic closure, public publication, or universal quality score is inferred. Future benchmark and fault-injection evidence needs explicit adapters when such reports are implemented.
