<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/08_CONTRATS_IA.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: f19c001e436e3685b3f19439f1becacc6d99d0ff3b3bee6e5d846a02b41146a1 -->

# 08 — Contrats de transport, SDK et intelligence artificielle

## 8.1 Contrat de domaine

Les missions et retours natifs portent `generation_id`, `mission_id`, `manifest_sha256`, `kind` et une version explicite. Une assertion ENR contient `subject_id`, `predicate`, `object` (type/value), `statement`, `context`, `facets`, `source_id`, `quote`, `start_offset`. Les champs `canonical_admissions: 0` et `publication_authorized: false` sont impératifs. L'allowlist est propre à chaque source et le moteur contrôle les identités, facettes, citations (5–500 caractères Unicode) et positions. Un bilan par source distingue les déclarations des mesures. La politique de réserves et d'idempotence est définie ci-dessous.

## 8.2 Transport natif

Les enveloppes sont `encyk.v9.pack/1` et `encyk.v9.return/1`. Versionner et qualifier les validateurs avant émission de missions. Toute génération ou version inconnue est refusée indépendamment du nom de fichier.

| Fichier dans le pack cible | Fonction |
|---|---|
| manifest.json | Contrat, generation_id, mission_id, kind SEL/ENR, branche, époque, références, inventaire des fichiers et hashes |
| LIRE_MOI.md | Prompt directeur bref et procédure de retour |
| corpus/ | Textes intégraux exacts ENR, ou inventaire/extraits SEL |
| sources.json | Identifiants, révisions, titres, origines, localisateurs, métriques et attribution |
| identities.json | Identités autorisées **par source**, références et contexte distincts |
| catalog.json | Facettes, concepts, labels et règles applicables |
| human_mesh/context.json | Voisinage auxiliaire de référence, disponibilité explicite |
| tools/ | SDK hors ligne et contrat exécutable épinglé à la mission |

Les noms sont une organisation cible. Le manifeste est calculé sur une sérialisation canonique documentée excluant son propre champ hash ; les empreintes des fichiers couvrent leurs octets exacts. Le ZIP peut être réexporté, mais le manifeste et les sources restent les mêmes. Ne jamais inclure de secret local ou chemin privé inutile dans une mission. L'IA ne reçoit aucun droit d'écriture sur le registre ni accès obligatoire à Internet.

Un retour comprend un `return.json` (enveloppe, décisions ou faits et bilan) et, si le contrat le prévoit, les pièces justificatives non exécutables. Le retour doit porter generation_id, mission_id, manifest_sha256 et version. Le fichier `contracts/return.example.json` illustre seulement l'intention de ce futur format. Les IDs sont fictifs ; il ne faut pas le déposer dans la Station. Le vrai SDK sera l'autorité de syntaxe, pas cet exemple. Pour SEL, chaque décision référence le candidat/route du manifeste avec statut SELECT/REJECT/HOLD et motif. Pour ENR, les objets et facettes suivent le chapitre 04 ; l'allowlist de la source concerne le sujet et tout objet entity ainsi que les références structurées du contexte. Les champs inconnus ou sensibles sont traités selon le schéma, jamais interprétés comme code.

## 8.3 Validation et politique d'import cible

La réception est séquentielle par lot, avec identifiant d'opération et résultat par fichier. Avant extraction : vérifier ZIP, limites de taille/nombre/ratio, noms de chemins, liens, doublons de fichiers et type ; prévenir traversal, zip bomb, écrasements et exécution de contenu. Après extraction bornée : parser JSON strict, rejeter les versions inconnues et vérifier l'identité génération/mission, l'empreinte du manifeste durable, l'autorisation de publication nulle, la présence des fichiers requis et le périmètre. Le nom du ZIP n'est pas une preuve d'identité. Conserver les octets originaux et leur hash dans une zone contrôlée ; ne pas exposer leur contenu comme HTML actif.

Rejeter intégralement une enveloppe incompatible ou corrompue. Pour une enveloppe valide, conserver les faits individuellement admissibles et enregistrer les anomalies des autres, sans inventer de correctifs. L'écriture des faits retenus, preuves, facettes, occurrences, couverture, reçu, état terminal et libération des réservations est atomique. Le résultat `IMPORTED_WITH_RESERVES` distingue la réussite documentaire partielle d'un échec technique. Pour un fait invalide, conserver le retour brut et son motif ; ne pas demander une deuxième conversation si l'acquisition utile est déjà disponible. Une correction ultérieure devient une mission/commande explicite, sans écraser le reçu. Si le retour entier est refusé, la mission reste ouverte et la réservation est conservée jusqu'à décision explicite. Cette politique est un critère de qualification obligatoire.

Le moteur vérifie citations exactes et positions, cohérence de couverture, nombres finis, types, dates et précisions, facettes, bornes, autorisations et preuves. Une réparation mécanique d'offset ne peut être faite que si la citation exacte est unique dans le bon texte ; conserver la trace du changement. Un bilan contradictoire ne peut être silencieusement déclaré terminé. Le rejeu du même retour accepté donne le reçu antérieur ; un retour différent pour la même mission close est conservé en anomalie sans effet métier. Détecter les fichiers identiques au niveau ZIP et les doublons logiques après parsing selon une canonicalisation versionnée. Le hash ne valide pas le contenu intellectuel.

## 8.4 SDK cible et ergonomie IA

Le SDK doit partager les mêmes validateurs métier que le serveur ou être généré depuis les mêmes contrats. Fournir une aide lisible et un parcours court : inventory, read, locate, entities, init, add, cover, validate, repair, build. Les signatures exactes seront définies dans le SDK livré. La création d'un retour compact ne doit pas imposer de formulaires par section. La validation locale est une aide ; elle ne confère aucune admission canonique. Pas d'installation de dépendances réseau dans une conversation ordinaire. Chaque mission reste autonome si la bibliothèque est déjà connue.

### Prompt directeur ENR proposé

> Imprègne-toi du corpus offert. Comprends les référents, les relations, les mécanismes et leur contexte ; transforme cette compréhension en une empreinte sémantique Kristal aussi riche, fine et fidèle que possible. Le corpus entier est ta matière intellectuelle, pas un formulaire à remplir. Le Human Mesh relie les contributions humaines lorsqu'elles sont étayées ; ne force aucune attribution. Utilise les identités proposées quand elles sont exactes et les relations spécifiques quand elles expriment le sens ; conserve un texte précis si l'identité demeure incertaine. Préserve les qualifications et les preuves. Les référentiels aident à comprendre ; seules les sources de la mission étayent les faits nouveaux. Le temps humain est notre ressource rare. Exploite généreusement tes capacités dans cette unique mission ; aucun quota de faits, de temps ou de sections. Le SDK et la bibliothèque sont à ton service. Déclare honnêtement le bilan par source. Aucune identité ni assertion inventée. Rends uniquement le ZIP prévu, sans admission canonique ni publication.

### Prompt directeur SEL proposé

> Examine les sources proposées dans la perspective UNESCO de la mission et leur potentiel de contribution au patrimoine commun. Sélectionne ce qui apporte une matière documentaire substantielle ; rejette le bruit attesté ; conserve en HOLD les cas réellement ambigus. Les humains, œuvres, institutions et événements peuvent être pertinents au même titre que les concepts et phénomènes. Ne force ni volume de sélection ni répartition artificielle. Utilise les identifiants et motifs du contrat. Rends un seul ZIP de décisions, sans faits ajoutés ni modification des référentiels.

Le contrat de transport doit rester plus court que la matière offerte ; les contraintes techniques résident dans le SDK et aux frontières stratégiques, non dans une répétition de directives intellectuelles.

## 8.5 Contrats spécialisés à qualifier

En plus des SEL/ENR, la correction d'issue, la contre-analyse, l'évaluation documentaire externe, le transport groupé SEL et les propositions NOISE ont chacun un contrat natif distinct. Le chapitre [17](17_QUALITE_ET_EXCEPTIONS.md) définit les frontières de mutation et de validation. Aucun de ces formats n'est un retour ENR ordinaire ; le SDK et le serveur doivent reconnaître explicitement leur version et refuser les confusions.
