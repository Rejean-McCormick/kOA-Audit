<!-- Frozen source: https://github.com/Rejean-McCormick/Koali-Spaces/blob/cec86b30f94822dfb84544b4bd1fc83191608fcd/docs/09-security/04-failure-behavior.md | commit: cec86b30f94822dfb84544b4bd1fc83191608fcd | SHA-256: 585849f79eb6ac70b3a1522714e08a87d46538263aabc9c4636176d650dd6172 -->

# Fail-closed et erreurs visibles

**Classe : Normatif**

- manifest invalide -> contribution rejetée ;
- module optionnel manquant -> omis/unavailable selon policy ;
- module required manquant -> activation bloquée ;
- capability absente -> route/widget non admis ou access denied ;
- runtime child indisponible -> surface unavailable/degraded, jamais substitution silencieuse ;
- control state absent en production -> 503/unavailable ;
- assets offline incomplets -> ne pas revendiquer la disponibilité offline.
