<!-- Frozen source: https://github.com/Rejean-McCormick/Koali-Spaces/blob/cec86b30f94822dfb84544b4bd1fc83191608fcd/docs/07-global-surfaces/07-provider-model.md | commit: cec86b30f94822dfb84544b4bd1fc83191608fcd | SHA-256: b06788fbfd7845036876719644e9ce9a458bd179b6deaa71414cad521b91b98d -->

# Provider model global

**Classe : Architecture cible**

Providers recommandés :

- SearchProvider ;
- TaskProvider ;
- StatusProvider ;
- CounterProvider ;
- ResumeProvider.

Chaque provider : identité stable, owner, capability requirements, offline behavior, staleness, bounded timeout et target routes déclarées.

Un provider de vue est non autoritatif. Il ne doit ni exécuter une transaction cross-owner ni cacher sa staleness.
