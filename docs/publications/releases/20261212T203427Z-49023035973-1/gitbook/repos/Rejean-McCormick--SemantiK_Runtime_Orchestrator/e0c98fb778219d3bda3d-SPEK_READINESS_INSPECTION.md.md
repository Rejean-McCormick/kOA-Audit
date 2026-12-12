<!-- Frozen source: https://github.com/Rejean-McCormick/SemantiK_Runtime_Orchestrator/blob/27ce93fb93a5a6cec5b638be318e3a106fe781de/docs/SPEK_READINESS_INSPECTION.md | commit: 27ce93fb93a5a6cec5b638be318e3a106fe781de | SHA-256: f441a6ac6a4d7f190a5bce2902076c0c2160f796f500199b7a232305d2eaa5a9 -->

# Inspection stricte d'un profil pour Spek

Nouvelle commande, sans mutation et sans activation :

`semantik-runtime-orchestrator inspect-profile --runtime-root <runtime> --language fr --profile agriculture-reference-1`

Le contrôle vérifie le binding d'activation, l'état RELEASED, les fichiers
normatifs, les SHA256, la présence d'un `grammar.pgf` et l'attestation locale
de conformité. Un fichier source GF n'est pas un `.pgf` compilé.

Le résultat `LOCAL_ARTIFACTS_VERIFIED_EXECUTION_NOT_PROVEN` autorise seulement
une tentative de réalisation. Il **ne prouve pas** la réalisation correcte
du corpus. Sans artefact complet, le statut est `BLOCKED` et le code de
sortie est différent de zéro. Aucun artefact ne peut être publié par cette
commande.
