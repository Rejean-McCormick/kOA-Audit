<!-- Frozen source: https://github.com/Rejean-McCormick/Koali-Spaces/blob/cec86b30f94822dfb84544b4bd1fc83191608fcd/docs/06-surface-layer/06-implementation/31-fichiers-cibles-repo.md | commit: cec86b30f94822dfb84544b4bd1fc83191608fcd | SHA-256: a2cc260eae99fc2772354cd92fe934aab41260699de635ac7add6bbde26ba516 -->

# 31. Fichiers cibles recommandés dans Koali Spaces

Arborescence de code cible :

```text
src/
├── app/
│   └── apps/[moduleId]/[[...route]]/
│       └── page.tsx
├── components/
│   └── surfaces/
│       ├── SurfaceRenderer.tsx
│       ├── ApplicationHost.tsx
│       ├── LocalShellPageSurface.tsx
│       ├── RegisteredComponentSurface.tsx
│       ├── SurfaceBoundary.tsx
│       ├── SurfaceStatusView.tsx
│       └── ImmersiveExitControl.tsx
├── lib/
│   └── surfaces/
│       ├── types.ts
│       ├── resolve-surface.server.ts
│       ├── project-public-descriptor.server.ts
│       ├── runtime-registry.server.ts
│       ├── presentation-policy.ts
│       ├── lifecycle.server.ts
│       ├── health.server.ts
│       ├── transport.server.ts
│       ├── url-policy.ts
│       └── component-registry.ts
└── contracts/
    └── surface-layer/

server/
└── surface-runtime/
    ├── runtime-registry.mjs
    ├── lifecycle-adapter.mjs
    └── transport-registry.mjs

tests/
├── surface-resolution.test.ts
├── surface-public-descriptor.test.ts
├── application-host.test.tsx
├── immersive-mode.test.tsx
├── surface-status.test.ts
├── surface-security.test.ts
└── surface-routing.test.ts

tests-runtime/
├── surface-runtime-registry.test.mjs
├── surface-lifecycle-boundary.test.mjs
└── surface-transport-policy.test.mjs

scripts/
└── validate-surface-spec.mjs
```

Les noms exacts MAY être ajustés par l'implémentation, mais la séparation serveur/navigateur, runtime/presentation et lifecycle/render est normative.

`LOCK-KS-SURF-106` — **Les extensions de runtime Koali doivent être placées sous une propriété/namespace Koali, pas déguisées en modification canonique kOA.**
