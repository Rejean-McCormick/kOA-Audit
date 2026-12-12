<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/06_ACQUISITION.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: 69579a4f606f5e0538cbb87e256b9240666d411df724d4ca023501c33c5e2e95 -->

# 06 — Acquisition documentaire native

## 6.1 Cycle d'acquisition

Le moteur ne collecte pas d'abord des silos pour ensuite les connecter. Il découvre des sources via des routes thématiques, humaines et événementielles, propose leur sélection, acquiert des assertions sourcées et alimente simultanément les identités, les preuves et les facettes. Une source peut avoir plusieurs routes sans être dupliquée. La priorité du premier passage est l'étendue et la richesse de l'acquisition, non la clôture administrative des documents.

```mermaid
flowchart LR
A[Catalogue et Mesh] --> B[Découverte indexée]
B --> C[Routes et candidats globaux]
C --> D[NOISE contextualisé]
D --> E[SEL]
E --> F[ENR]
F --> G[Import privé]
G --> H[Assertions et preuves]
H --> A
E --> I[Apprentissage SEL]
I --> D
```

## 6.2 Découverte et stock admissible

Trois points d'entrée complémentaires sont disponibles : concept UNESCO, personne/contribution, événement/document. Le moteur développe les routes par les index locaux (titres, relations, ancres et liens d'articles), avec un curseur par méthode, concept et époque. Les paramètres bornent les opérations techniques, non les connaissances cumulables. Répartir la découverte entre concepts peu couverts et routes productives ; ne pas s'épuiser sur une ancre en oubliant les autres. Ne pas forcer une égalité mécanique de volume entre concepts de tailles différentes. Préserver la provenance de chaque route et les alternatives.

Le stock distinguera au minimum candidats découverts, admissibles, protégés, réservés, sélectionnés, rejetés, HOLD, traités, partiels et sans assertion pertinente. Un état global de source ne suffit pas pour exprimer une décision de pertinence par route. Une décision négative pour une perspective n'interdit pas la source dans une autre. Une source déjà enrichie peut être reclassée sans extraction répétitive ; les besoins documentaires réellement distincts peuvent justifier un complément explicite.

Tous les concepts sont admissibles par défaut. Ne pas interpréter un compteur global comme le stock d'une branche. Pour un poste vide, fournir une cause précise : stock nul, réservation concurrente, routes filtrées, source inaccessible, recherche en cours, erreur, ou recherche bornée sans résultat. Si l'index est indisponible, ne pas déclarer le stock épuisé. La relance doit être bornée avec un délai approprié, sans boucle de remplissage à vide.

## 6.3 SEL — sélection raisonnée

Viser jusqu'à 300 candidats par mission, sur tous les concepts de la perspective, selon le stock réel. Un lot plus petit est acceptable lorsque la matière admissible manque ; il n'est pas une nouvelle limite par défaut. Fournir le titre, l'extrait et les routes qui permettent une décision. L'IA juge la pertinence documentaire et la valeur d'extraction, pas la conformité à un quota de sélection. Les décisions portent sur un identifiant de candidat/route offert et doivent être rattachées à la mission. SELECT, REJECT et HOLD restent distincts. Un candidat non répondu revient dans le stock admissible, sauf règle explicite du contrat.

Le contexte peut inclure les identités humaines pertinentes. Une personne n'est pas rejetée au seul motif qu'elle est humaine. Une sélection peut ouvrir plusieurs perspectives ; le moteur conserve la route de décision et les autres routes valides. Préférer une ENR lorsque le stock sélectionné permet un corpus utile ; sinon préparer SEL ou poursuivre la découverte. Éviter de bloquer une branche parce qu'un complément est en réserve.

## 6.4 ENR — corpus intensif

| Paramètre | Politique |
|---|---|
| Taille cible | 70 000 mots source |
| Débordement final | Jusqu'à 80 500 mots |
| Articles | 60 maximum |
| Grand article | Isolé, même au-delà du plafond ordinaire si nécessaire ; exception annoncée |
| Faits, sections, durée d'analyse | Aucun quota intellectuel |
| Sources | Révisions intégrales exactes et localisateurs ; pas d'extrait pris pour la totalité |
| Identités | Autorisées par source, contexte de référence séparé |

Le dimensionnement utilise un comptage de mots déterministe documenté. Il sélectionne un ensemble utile de sources sans imposer un nombre minimal d'articles ; le débordement final ne doit pas conduire à choisir des lots arbitrairement plus gros. Une source exceptionnellement grande doit être traitée selon la limite de transport réellement qualifiée et sans tronquage silencieux. Si elle dépasse cette capacité, signaler un cas de traitement séparé plutôt que créer un pack inutilisable.

La densité d'assertions ne constitue pas une cible de rendement obligatoire. L'IA doit comprendre les mécanismes, les relations, les conditions, les concepts et les contributions, puis en produire une empreinte autonome et sourcée. Le contexte humain aide, sans imposer des faits sur les personnes. Un ENR ne fabrique ni cours, ni graphe de présentation, ni document Spek supplémentaire.

## 6.5 Couverture et compléments

Un bilan honnête par source : `processed` (première exploitation déclarée achevée), `incomplete` (matière restant à exploiter), `no_relevant_claim` (aucune assertion pertinente pour ce lot), `blocked` (obstacle explicite). Les notes restent utiles pour les deux derniers états et pour les lacunes. Les détails de section sont facultatifs. La couverture mesurée (citations, sections citées) et la couverture déclarée sont distinctes. Une citation de section ne prouve pas sa lecture complète.

En mode d'acquisition de premier passage, les PARTIAL sont différés, y compris en concentré par défaut V9 : ne pas les réarmer automatiquement à chaque activation. Le complément est une campagne explicite de maturation/acquisition complémentaire, avec contexte des preuves existantes. Cette politique doit être qualifiée dans les deux modes. Un nouvel article peut prendre priorité sur un PARTIAL sans considérer ce dernier terminé.

## 6.6 NOISE indépendant et réapprentissage

NOISE filtre une route ou une famille documentaire attestée, jamais une personne ou un mot pris isolément. Les règles appliquent : branche + concept + origine + ancre + chemin exact ; contraintes P31/P279 vérifiées ; frontières de mots ; routes alternatives préservées ; type inconnu ou mixte protégé ; SELECT/HOLD/réservations protégés. Le nouveau modèle associe la décision à la route et son époque. Pas d'exclusion universelle extrapolée depuis une branche.

La calibration est indépendante des dix postes ; jusqu'à dix perspectives par opération groupée est une limite opérationnelle, pas une règle sémantique. Exporter inventaire et échantillon stratifié avec témoins et couverture réelle. Simuler, présenter les routes et candidats nouvellement exclus, vérifier les protections et les conflits, puis activer explicitement une version compatible. Les hypothèses de bruit sont des suggestions à requalifier sur les routes actives. Les motifs SEL (SUBSTANTIAL_RELEVANCE, AMBIGUOUS_RELEVANCE, LEXICAL_NOISE, RELATIONAL_NOISE, WRONG_BRANCH, LOW_RELEVANCE, DOCUMENTARY_POOR, INSUFFICIENT_EVIDENCE, REDUNDANT, OTHER_REJECT) constituent le vocabulaire de base du contrat. Un rejet ponctuel ne démontre pas un bruit systématique.

Les suggestions apprenantes sont distinguées de l'activation. Si l'échantillon contredit la règle, retenir la matière. Une règle désactivée peut rendre des routes admissibles sans modifier les assertions déjà acquises. Le système ne relance pas automatiquement une mission ouverte à cause d'une calibration.

## 6.7 Développement des routes

Voir [16 — Acquisition avancée](16_ACQUISITION_AVANCEE.md) pour les curseurs, le réemploi, les compléments, les opérations groupées et les garde-fous de découverte.
