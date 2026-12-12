<!-- Frozen source: https://github.com/Rejean-McCormick/Koali-Spaces/blob/cec86b30f94822dfb84544b4bd1fc83191608fcd/docs/06-surface-layer/05-integrations/32-onboarding-conformance-profile.md | commit: cec86b30f94822dfb84544b4bd1fc83191608fcd | SHA-256: 12fd09de58028db6b3569a43daea11e214df3252126d020d46a8f3f925f6e331 -->

# 32. Application Conformance Profile

Une application complète ne peut pas être onboardée uniquement avec :

```text
moduleId + URL
```

Elle doit fournir un `ApplicationConformanceProfile` validé.

Le profil couvre au minimum :

```text
owner + owner UI boundary
runtime registration reference
transport requirements
embed headers / frame compatibility
authentication boundary
initial deep-link behavior
router ownership
browser permissions
storage/service worker constraints
offline behavior
health/readiness
lifecycle owner/broker
known limitations
conformance evidence
```

Le schéma de base est :

```text
schemas/application-conformance-profile.schema.json
```

`LOCK-KS-SURF-153` — **Toute `local_module_surface` onboardée pour une baseline de production doit posséder un Application Conformance Profile validé ; une URL fonctionnelle seule ne constitue pas une intégration conforme.**
