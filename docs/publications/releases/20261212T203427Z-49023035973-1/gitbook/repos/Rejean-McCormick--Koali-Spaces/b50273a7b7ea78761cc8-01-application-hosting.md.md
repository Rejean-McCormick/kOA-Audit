<!-- Frozen source: https://github.com/Rejean-McCormick/Koali-Spaces/blob/cec86b30f94822dfb84544b4bd1fc83191608fcd/docs/11-integrations/01-application-hosting.md | commit: cec86b30f94822dfb84544b4bd1fc83191608fcd | SHA-256: a7a98a0f3c9574db51b968de12877f809c4fa12d542e8b155cb78d55a559daca -->

# Hébergement d’application

**Classe : Normatif**

Mode normal : application nested dans la main surface avec chrome Koali minimal. Mode immersive : Koali masque module selector/topbar/sidebar/padding pour donner le viewport à l’application, tout en gardant une sortie parent-owned.

Le child garde son shell interne. Koali ne tente pas de mapper chaque page interne dans sa sidebar.

L’ApplicationHost n’est pas un process manager et ne résout pas de runtime secret côté browser.
