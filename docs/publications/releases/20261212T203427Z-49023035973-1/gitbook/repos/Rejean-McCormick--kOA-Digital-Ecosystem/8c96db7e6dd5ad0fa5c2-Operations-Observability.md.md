<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/wiki/Operations-Observability | commit: 2eacb1b94e5305ce5f6937772bf1efc605b9b408 | SHA-256: 28bcd3f2d5b1ed9010292ac83ec23dee6ef3b4782b081896188c21372c719818 -->

# Observability

Observability follows authoritative owners rather than creating a synthetic global state.

## Runtime Pack

Observe `kristal_runtime` verification, active Runtime Pack identity, activation/rollback receipts and runtime health. Observe kOA Node Agent receipts separately when a privileged host transition occurs.

## Release

Observe Release Set/channel compatibility independently from Runtime Pack verification/activation.

## Koali Spaces

Observe Space activation, runtime registration, readiness and presentation state separately from product business state and Kristal Runtime Pack state.

## Cross-system protocol

Where Interaction Kernel Profiles are adopted, observe delivery/retry/idempotency/reconciliation independently from target-domain completion. Until product/platform adoption is explicit, do not label all kOA-Linux internal interactions as IK traffic.

## Companion diagnostic and documentation readers

**[kOADiag](https://github.com/Rejean-McCormick/kOADiag)** records scoped cross-repository observations, including interface, local service, and evidence checks. Its output is not an ecosystem-wide certification or a replacement for owner tests. **[kOA Doc Server](https://github.com/Rejean-McCormick/kOA-Doc-Server)** provides read-oriented document, wiki, AI navigation, and RepoSurveyor access; exported ZIP files are not a release verdict. Read the [hinge tooling map](Ecosystem-Tooling) and [implementation status](Implementation-Status) before interpreting either surface as evidence.
