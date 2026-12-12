<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/03_HUMAN_MESH.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: 836dc33f1d4b13c0899f1f59469323761bbdbcc4d1f28f346fe057d6f8f51e80 -->

# 03 — Human Mesh : fondation spatiotemporelle

## 3.1 Nature du maillage

Le Human Mesh est une dimension native des identités et des relations, pas une 89e branche autonome de production ni un second canon. Il donne accès à l'aventure humaine du savoir : qui a contribué à quoi, dans quel rôle, où, quand, selon quelle source et avec quelles limites. Les objets naturels et abstraits restent pleinement représentables sans personne associée.

Le maillage distingue trois couches : (1) références externes et classification vérifiée ; (2) relations documentaires privées sourcées ; (3) vues dérivées de navigation. Une donnée Wikidata peut guider une recherche sans devenir une assertion documentaire nouvelle. Une relation vers un humain offerte en contexte n'est pas une preuve de cette relation.

## 3.2 Identité et désambiguïsation

Chaque personne reçoit un ID interne stable (`node:…`). Une référence `wd:Q…` est un ancrage externe versionné. Le moteur, non l'IA de mission, contrôle les références. La vérification P31=Q5 dans l'index complet et épinglé permet l'amorçage de la classification PERSON ; elle ne constitue pas une qualification canonique Kristal. Les noms, traductions, variantes et alias sont recherchables, jamais clés uniques. Homonymie, fusion de QID, redirect et classification contestée doivent rester explicites ; aucune fusion par simple label. En cas de doute, garder un texte précis ou une observation non résolue. Ne pas inventer un QID, un ID interne ou une personne.

Le registre représente les personnes, entités, identités locales, lieux, événements, institutions, œuvres et concepts par des types qualifiés, éventuellement multiples. Un concept de classement UNESCO est distinct d’une entité qui représente un concept.

## 3.3 Fondation et extension

- Charger le catalogue des identités humaines disponibles sous forme de références externes, indépendamment des candidats et des connaissances documentaires.
- Dédupliquer les références ; vérifier Q5, existence, label et époque via recherche indexée dans l'index épinglé. Compter vérifiées, non confirmées, invalides et ignorées séparément.
- Enregistrer identité, provenance de vérification et référence externe, sans fabriquer une assertion documentaire. Une classification incertaine reste à examiner.
- Étendre le Mesh au fil des routes de découverte et des sources pertinentes, dans toutes les perspectives. Les millions de notices restent dans l'index externe ; consultation à la demande.

L'amorçage accepte une liste indépendante de QID, avec manifeste, hash, époque et curseur de reprise. Une source d'identités préexistantes peut être utilisée une fois ; son historique de production n'est pas chargé. L'opération est idempotente, bornée par lot et mesurée.

## 3.4 Contributions et événements

Représentation minimale d'une contribution comme assertion ou groupe d'assertions reliées à un acteur, un objet, une activité et des preuves. Un événement peut avoir plusieurs participants, rôles et localisations. Les relations doivent distinguer découverte, observation, invention, auteur, co-auteur, édition, enseignement, apprentissage, institution, diffusion, contestation et autres rôles étayés ; le vocabulaire reste extensible. Le type du rôle ne peut être déduit de la simple mention du nom.

| Élément | Contenu et règles |
|---|---|
| Acteur | Personne ou collectif identifié ; texte si non résolu |
| Objet | Œuvre, phénomène, technique, théorie, institution, activité ou autre référent |
| Rôle | Relation orientée, précise, qualifiée par le contexte |
| Temps | Date ou intervalle, précision, calendrier, incertitude, limites ouvertes si attestées |
| Espace | Référence de lieu, contexte territorial et période ; géométrie facultative, provenance |
| Preuve | Assertion(s) et citation(s) de la source ; attribution à l'auteur si nécessaire |

Ne pas transformer une date d'édition en date de découverte, un lieu de naissance en lieu d'activité, une affiliation en causalité, ou un nom cité en auteur. Les événements historiques peuvent avoir des bornes approximatives ; ne pas inventer une date complète. Les lieux historiques ne se confondent pas avec les frontières contemporaines. Une relation inverse est navigable sans être importée comme fait supplémentaire.

Le prototype conserve un contexte JSON opaque et accepte une date de forme syntaxique simple. Il ne possède pas encore ce modèle temporel/spatial structuré. Le schéma cible devra préserver les valeurs originales, distinguer précision et incertitude, valider les références et ne pas inférer de bornes sans preuve.

## 3.5 Entrées de découverte et usages

Entrée humaine : personne pertinente → contributions/œuvres/affiliations → sources ; entrée UNESCO : concept → sources et personnes pertinentes ; entrée événement/document : acteurs, lieux, période et thèmes. L'expansion est bornée et indexée ; les routes sont enregistrées avant sélection. Aucun humain n'est rejeté pour sa seule classification Q5. Aucune fiche biographique systématique n'est exigée : extraire les relations pertinentes selon le corpus.

Exemple de navigation fictif : une source décrit une enseignante qui publie une méthode de formation agricole dans une institution et une année données. Une identité, une œuvre, une contribution et leurs preuves peuvent nourrir les facettes Éducation et Agriculture, et le parcours chronologique. Aucune facette Afrique n'est ajoutée sans pertinence étayée. Une même source non humaine peut décrire un mécanisme biologique indépendamment de ce réseau.

## 3.6 Contexte de mission

Offrir des identités résolues par source, des labels et indices de désambiguïsation, un voisinage antérieur borné, les preuves déjà disponibles si pertinentes. Le contexte doit être marqué `REFERENCE_ONLY_NOT_SOURCE_EVIDENCE`. L'absence de contexte humain n'interdit pas une mission non humaine. Distinguer `OBSERVED`, `ABSENT`, `UNAVAILABLE` : une panne de lecture n'est pas un humain inexistant. Préférer un parcours documentaire sûr à un blocage systématique, mais refuser l'utilisation d'identités non autorisées.
