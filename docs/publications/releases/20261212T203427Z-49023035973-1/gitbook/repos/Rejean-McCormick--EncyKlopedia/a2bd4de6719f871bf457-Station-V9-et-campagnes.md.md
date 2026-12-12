<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/wiki/Station-V9-et-campagnes | commit: 1c8280c6fd3b6e3f1eddbe08e92eeeae009f2447 | SHA-256: 211fe9e26353d54b7347f2d6bc2b448d5ec3cc2c5fe7f824cd8984692923c08d -->

# Station V9 et campagnes

La Station coordonne dix postes de production. Les conversations ChatGPT sont les postes de travail documentaires ; leur ouverture et le transfert des packs demeurent des actions opérateur. Le moteur local ne prétend pas piloter automatiquement l'application ChatGPT.

## Deux modes

| Mode | Affectation |
|---|---|
| Concentré | Jusqu'à dix postes sur la même perspective |
| Dédié / distribué | Un poste par branche affectée, jusqu'à dix branches |

Les deux configurations sont distinctes. L'exploration d'une autre branche ne doit pas changer le mode ni l'affectation des postes. En mode dédié, le renouvellement des missions conserve le numéro de poste et sa branche. Les transitions, pauses et annulations doivent préserver le travail en cours et être explicites.

## Cycle opérateur

Compiler ou récupérer la bibliothèque commune, la transmettre une fois par nouvelle conversation, puis utiliser « Copier + ZIP » pour chaque mission. Ne pas changer les entrées d'une mission existante. Déposer les ZIP de retour, suivre la file, puis prendre les nouveaux packs READY. Les imports sont prioritaires sur la découverte ; le remplissage reprend selon l'état de la production et les réservations.

Le transfert natif Win32 du prompt et du fichier ZIP est prévu ; en cas d'échec, le texte exact et le téléchargement constituent le secours. Le collage réel dans ChatGPT reste à qualifier.

## Lots interrompus (DEV.7)

Un lot conserve ses positions reçues et manquantes après redémarrage. La reprise doit compléter les positions indiquées avec les fichiers correspondants. La clôture incomplète nécessite une confirmation explicite. Un même ZIP présent dans plusieurs lots ne doit être importé qu'une fois ; un lot scellé permet ce traitement sans dépendre d'un autre lot encore ouvert.

Un ZIP altéré en stockage déclenche une protection des écritures : ne pas le traiter comme un refus documentaire. Voir [[Exploitation-et-securite]].

La recette locale a exercé dix missions concentrées, dix perspectives dédiées et des retours hors ordre. Le parcours complet dans un navigateur réel et la campagne de plusieurs vagues restent ouverts.

[[Workflow-de-production]] · [[Contrats-SEL-ENR]] · [[SmartAudit]]
