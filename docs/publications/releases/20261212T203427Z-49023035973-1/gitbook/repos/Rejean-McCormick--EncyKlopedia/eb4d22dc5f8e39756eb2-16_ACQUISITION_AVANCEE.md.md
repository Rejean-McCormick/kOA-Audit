<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/16_ACQUISITION_AVANCEE.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: e95aac6be6a163e82165f80ecd03df48f39b932b479fd7286f0db0c03e5cfb5b -->

# 16 — Acquisition avancée : routes, réemploi et autonomie

## 16.1 Découverte, diversité et disponibilité

La découverte exploite cinq familles de routes complémentaires, chacune avec ses propres curseurs et ses preuves de pertinence.

un moteur de découverte incrémentale fournit des candidats documentaires et des identités à vérifier. Un candidat représente une source potentielle, une ou plusieurs routes justifiant sa pertinence et un ou plusieurs liens de facette à examiner. Identité et source sont globales ; une décision de pertinence demeure contextualisée. Une page rejetée pour une facette peut être retenue ailleurs. La détection Q5 enrichit la fondation d'identité sans interdire de lire la page biographique si elle apporte des contributions documentées. Une route humaine n'est ni une décision SEL ni une assertion de savoir.

| Route | Entrée | Sortie / protection |
|---|---|---|
| Graphe | ancres vérifiées, relations choisies, cursor | QID et chemin orienté, propriétés, époque de l'index ; ne pas inférer une preuve d'un chemin |
| Lexicale | libellés et alias multilingues du catalogue | page candidate, frontière de mot, langue et ambiguïté ; pas de rapprochement par sous-chaîne seule |
| Liens internes | source lue ou sélectionnée | titre exact, page cible, origine et révision ; distinguer redirection et homonymie |
| Relations UNESCO | concepts liés, chemin de référentiel | suggestion de parcours, pas attribution automatique d'une nouvelle facette |
| Human Mesh | personne vérifiée, contribution/rôle et événements pertinents | pages et contextes liés, ancre humaine avec provenance ; pas de liste de biographies arbitraire |

Chaque route expose `epoch`, `scope`, `cursor`, `scanned`, `new_candidates`, `new_routes`, `pending`, `unavailable`, `termination_reason`. Les curseurs sont indépendants par famille, perspective et époque. Une fenêtre de découverte a un budget de travail et un temps maximum, arrêt coopératif entre lots atomiques. Une borne par opération protège les ressources ; aucun compteur de fenêtres ne condamne définitivement une perspective. Réapprovisionner selon un seuil de stock utile mesuré, configurable explicitement ; déprioriser temporairement une route sans progrès, réévaluer lorsqu'une époque ou un stock change. Ne pas refaire une requête identique à vide dans la même vague.

La découverte manuelle et la découverte automatique utilisent les mêmes services. Mode « Découvrir seulement » utile pour calibrer NOISE ou inspecter un domaine sans réserver de poste. En mode actif, le service planifie les découvertes nécessaires au remplissage, rend la main aux retours en attente et reprend depuis le dernier curseur. Pause de découverte distincte de la pause des missions. Les opérations longues ne tiennent pas de transaction SQL ouverte pendant les lectures d'index ou la compression ZIP. La consultation d'une branche ne modifie jamais ses paramètres.

## 16.2 Réemploi documentaire et compléments

Le réemploi est natif : une source immuable est stockée une fois ; chaque résultat de lecture possède un profil d’extraction, une version de contrat et une portée. Les facettes nouvelles relient les assertions existantes avec justification. L’empreinte existante est un contexte, jamais une preuve nouvelle. Les dimensions réellement nouvelles justifient un complément.

Décider séparément : (a) source disponible et hash identique ; (b) couverture déjà observée ; (c) preuve de pertinence de la facette ; (d) gain potentiel. Une page déjà lue n'est pas un obstacle absolu à une nouvelle mission. Une page encore réservée n'est pas offerte à une autre mission active. Une révision neuve ou un profil d'extraction matériellement nouveau peut ouvrir un passage. Lors d'une demande explicite de complément, fournir prior claims, preuves et couverture, ne pas effacer les acquis, éviter le réarmement répété sans gain. Un résultat zéro gain ne signifie pas que la science est terminée : ranger en attente de réexamen avec raison et signal de réactivation. Le premier passage intensif ne doit pas être bloqué par la dette PARTIAL.

## 16.3 NOISE indépendant et apprentissage

Le service NOISE offre calibration + export, calibration seule, export du stock, bilans SEL, simulation et activation groupée. Un lot couvre 1–10 perspectives ; les écritures restent sérialisées. Règles versionnées : route exacte, concept/facette, type P31/P279 attesté, témoins et raison. Alternatives valides, types inconnus ou mixtes, SELECT/HOLD et missions réservées sont protégés. L’activation n’est jamais un effet secondaire d’un import.

Workflow unique : sélectionner périmètre → calibrer/exporter ou inspecter → importer une proposition de règles → visualiser le delta, protections, témoins → activer explicitement. Simulation liée à `generation_id`, époque source, version de règles, empreinte de la proposition et stock affecté ; vérifier la fraîcheur juste avant l'écriture. Afficher différence entre routes filtrées et sources réellement exclues. Désactivation règle par règle ou lot, réversible avec recalcul contextualisé ; pas d'effacement de faits. Les lots d'opérations et résultats par perspective persistent après redémarrage. Une erreur locale n'annule pas les autres résultats valides. Une règle appliquée ne réécrit jamais un pack SENT. Un renouvellement des READY est une opération explicite avec aperçu ; les SENT conservent leur contrat. Les motifs SEL sont normalisés mais le texte original demeure disponible. Suggestions de règles non automatiques, appuyées par exemples représentatifs et contre-exemples.

## 16.4 Lire beaucoup, demander peu

Fournir corpus entier, carte des sections optionnelle, extraits d’aide non probants, SDK autonome, identités exactes par source et contexte des relations déjà sourcées. Aucun quota de faits, passes obligatoires, plafond de prompts ou score de maturité ne réduit le corpus. Un gros article isolé demeure possible dans les limites de transport. Contrôler les octets avant réservation et afficher toute limite ; pas de troncature silencieuse. Toute baisse de lot découle du stock et des capacités d’accès et de transport, jamais de PARTIAL ou du nombre de concepts couverts. Distinguer mots offerts et mots exploitables, sans prétendre mesurer la lecture interne de l’IA.
