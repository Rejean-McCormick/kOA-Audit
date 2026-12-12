<!-- Frozen source: https://github.com/Rejean-McCormick/Kompose/blob/651bb95fd68d84a16fcfbf63dbfcf3bb9de01d2a/docs/01-vision-et-perimetre.md | commit: 651bb95fd68d84a16fcfbf63dbfcf3bb9de01d2a | SHA-256: 39e796d546aa809c1ee86e45ea82958ae1f4cbd86946b202c30ac8cda186f171 -->

# 01 — Vision, portée et acteurs

## Intentions

Faire de KOMPOSE une expérience éducative où des **rôles complémentaires**, des **missions** et des **mémoires documentaires (Kristals)** encouragent les élèves à enquêter, à coopérer et à justifier leurs interprétations. La technologie soutient les échanges humains sans prétendre remplacer le travail de l'enseignant.

## Acteurs et autorisations

| Acteur | Fait | Ne fait pas |
|---|---|---|
| Élève | entre le code de capsule, voit les rôles publics, fait un diagnostic, choisit/prend son rôle, reçoit missions, questionne des Kristals | voit les résultats/relations privés de ses pairs, change le contenu approuvé |
| Gardien (élève) | détient une **capacité d'accès** contextualisée, transmet une invitation ou un indice, anime une interaction | prétend être une source historique authentique, monopolise définitivement le savoir |
| Enseignant | paramètre diagnostic, adaptations, relations, distribution; prévisualise et peut corriger; gère incidents | contourne sans trace les contraintes de sécurité ou accède à des données sans nécessité |
| Responsable éditorial | vérifie sources, perspectives, droits de diffusion, libellés et version | accède automatiquement aux données individuelles des enfants |
| Services KOMPOSE | applique règles, journalise les décisions, contrôle la diffusion | invente une réponse, publie des diagnostics, infère des relations sensibles |

## Hors périmètre de cette couche

SSO/gestion globale de compte, production audiovisuelle des capsules, LMS, moteur de scoring psychométrique, système générique de messagerie, moteur web complet, référentiel maître de contenu historique et observabilité centrale. On documente leurs **points de contact**, non leur réalisation.

## Règles de produit

- Les 20 rôles sont une **configuration d'exemple**, pas une limite codée. Une capsule peut avoir N rôles, des capacités et des rôles alternatifs.
- Un code de capsule seul ne doit **pas** exposer des données d'élèves; l'identification et l'accès à la classe nécessitent des protections distinctes.
- « Meilleur résultat » est un choix de gamification configurable, **pas** une affirmation scientifique sur la valeur des élèves.
- Conflit pédagogique : la sécurité et les aménagements priment sur la maximisation du score et les préférences.
- Les questions et réponses du Kristal sont définies par des auteurs, pas par un modèle génératif.

## Indicateurs de réussite souhaitables

Taux de participation, diversité des Kristals consultés, missions complétées, qualité des questions documentaires, équité des occasions d'assumer le rôle de gardien, nombre et motifs anonymisés de corrections par l'enseignant. **Ne pas** publier les classements ou utiliser les diagnostics pour profiler les enfants à long terme.
