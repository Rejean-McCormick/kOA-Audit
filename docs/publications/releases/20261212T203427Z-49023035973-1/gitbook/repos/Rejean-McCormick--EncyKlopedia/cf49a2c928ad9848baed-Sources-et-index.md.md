<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/wiki/Sources-et-index | commit: 1c8280c6fd3b6e3f1eddbe08e92eeeae009f2447 | SHA-256: 651435fc499f96dbb815c1c8c837acdbcb37a3f1c2d7f883f0853b846210e2f4 -->

# Sources et index documentaires

| Ressource | Fonction | Limite |
|---|---|---|
| UNESCO / SKOS | Concepts, relations, classification | Ne prouve pas un fait encyclopédique |
| Mappings P3916 | Alignements candidats | Ne vaut pas identification définitive |
| Wikidata compact / Skope | Identités, libellés, relations, découverte | Ne restitue pas nécessairement les statements complets |
| Index Wikipédia | Pages, titres, QID, révisions | Ne remplace pas le texte original |
| Index d'accès direct et corpus XML | Lecture de la révision épinglée | Une citation présente peut rester mal interprétée |
| Wikidata intégral et localisateur | Consultation de la notice brute | Exige les ressources qualifiées de lecture rapide |
| Bibliothèque native | Contexte, conventions et contrats | N'est pas une preuve documentaire de la mission |

## Exploitation

Les chemins sont ceux de la configuration locale, notamment les champs `wiki`, `wikidata`, `direct`, `xml`, `wikidata_dump`, `wikidata_locator` et `reader_python` documentés dans le développement V9. Ils ne doivent pas être présumés valides sur toute machine. Les index de source sont ouverts en lecture seule ; ne pas les reconstruire dans le cadre d'un simple diagnostic.

La découverte utilise des recherches bornées et des curseurs. Le lecteur intégral vérifie l'identité du QID et le localisateur associé au dump ; une ressource manquante ou divergente doit être signalée, pas remplacée par une notice déduite du compact. Le prévol de terrain examine les plans d'accès indexés et un échantillon de révisions XML.

Ne pas mettre les dumps, les notices privées ou les corpus de mission dans le wiki. L'accès à une source n'est pas une autorisation de publication.

[[Human-Mesh]] · [[Qualification-terrain]] · [[Registre-et-provenance]]
