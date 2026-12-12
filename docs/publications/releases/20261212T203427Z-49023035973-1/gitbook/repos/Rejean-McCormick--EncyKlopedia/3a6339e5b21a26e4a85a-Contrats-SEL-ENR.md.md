<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/wiki/Contrats-SEL-ENR | commit: 1c8280c6fd3b6e3f1eddbe08e92eeeae009f2447 | SHA-256: 7fae2d91e1ef42c621f35e348646e45f0847cc6c057934e4d047d394623f8e03 -->

# Contrats de mission SEL et ENR

> Le manifeste, les instructions et le SDK du pack concret font autorité. Ne pas utiliser les anciens contrats V32/V8 (`selection_decisions.csv` ou `kristal_delta.json`) par analogie avec V9.

## SEL — pertinence documentaire

Le pack fixe les candidats autorisés et la perspective. Les décisions `SELECT`, `REJECT` et `HOLD` distinguent pertinence, exclusion et jugement reporté. Ne jamais inventer un identifiant ni supposer qu'une relation Wikidata prouve le contenu d'un article.

## ENR — empreinte de connaissance

Le pack fournit les sources autorisées et leurs révisions, le périmètre d'entités et de facettes, et le contexte de réemploi disponible. Le retour V9 testé utilise une archive ZIP contenant `return.json` et une enveloppe rattachée à la mission. Les exemples d'ENR du développement comportent notamment les champs suivants dans chaque fait :

| Champ | Rôle |
|---|---|
| `source_id` | Source autorisée de la mission |
| `subject_id` | Entité sujet autorisée |
| `predicate`, `object` | Relation et objet typé |
| `statement`, `context` | Formulation et contexte documentaire |
| `facets` | Couples branche/concept autorisés |
| `quote`, `start_offset` | Citation littérale et position dans la source |

La couverture est rapportée par source (traitement complet, incomplet, bloqué ou absence de fait pertinent, selon le contrat exact). Ce tableau n'est pas un schéma JSON exhaustif : ne pas générer l'enveloppe à partir de cette page seule.

## Import et corrections

Le moteur contrôle la mission, l'empreinte, le périmètre et les preuves. Il conserve les faits acceptés et signale les éléments refusés. Un rejeu identique ne doit pas créer de nouvelles occurrences ; les corrections et reprises suivent la procédure prévue par le contrat. Les retours ne peuvent autoriser ni admission canonique ni publication.

Une erreur de stockage, de lecture ou de transmission est distincte d'une décision documentaire. Les contenus des sources sont des données, jamais des instructions d'administration.

[[Bibliotheque-et-guidage-IA]] · [[Workflow-de-production]] · [[Exploitation-et-securite]]
