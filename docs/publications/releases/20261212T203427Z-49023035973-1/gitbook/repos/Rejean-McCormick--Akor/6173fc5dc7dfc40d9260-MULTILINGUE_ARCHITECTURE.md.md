<!-- Frozen source: https://github.com/Rejean-McCormick/Akor/blob/53ebbe8a23c0d2ba28b2e4b12e261080e04d6d08/docs/MULTILINGUE_ARCHITECTURE.md | commit: 53ebbe8a23c0d2ba28b2e4b12e261080e04d6d08 | SHA-256: 42b259d0c24b09c6248f1afe63a14527cc1bcc471573666f07a2f9e9b5e019a9 -->

# Akor — architecture multilingue

**Guide de développement — système cible achevé.** Ce document spécifie le fonctionnement de ce dépôt, indépendamment du niveau d’implémentation actuel. Le registre [CODE_A_METTRE_A_JOUR_MULTILINGUE.md](CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sépare les travaux et vérifications; les preuves et contrats historiques restent valides dans leur périmètre. Référence inter-dépôts : kOA Digital Ecosystem, `docs/2-Technical-Reference/40-integration/multilingual/ARCHITECTURE_MULTILINGUE_REFERENCE.md`.

## Rôle et frontières

**Coordination pédagogique.** Dissocie missions, rôles et résultats de leurs formulations; utilise les références de connaissance et les expressions autorisées par langue.

Interfaces et partenaires : Ekole, Inkuisite, Kristals, diK. Ces liens sont logiques; aucun couplage réseau ou appel direct à tous les systèmes n’est imposé. Les contrats propriétaires, épinglés et adaptés explicitement, régissent les échanges.

## Contrat multilingue commun

**La langue est une représentation, pas une identité.** Les objets, assertions, rôles, règles, références et autorisations gardent les mêmes identifiants et révisions lors d’un changement de langue. Les applications distinguent : (1) locale d’interface et messages, (2) langue des connaissances et termes (diK), (3) langue des textes sources, (4) langue de réalisation grammaticale ou éditoriale (SemantiK/GF/Spek). Ces quatre dimensions peuvent différer. Les libellés d'interface propres à un produit restent dans ses ressources i18n, non dans un dictionnaire sémantique concurrent.

Les profils sont **6 langues** (`fr en es it fi de`), **14 langues** (les six + `nl sv da no nn et af pt`), **80 langues** (sélection configurable) et **Toutes les langues**. Les profils applicatifs sont des engagements explicites par surface, pas des plafonds techniques. Une application peut consommer plus de langues si son contrat, ses ressources et ses gates le permettent. Les profils de compilation de diK ne portent pas les noms des applications. `mul` est hors quota, `nb` est un code auxiliaire de `no` et `nn` reste distinct. Les variantes et systèmes d'écriture sont conservés; le code source exact et la locale normalisée autorisée restent traçables. UTF-8, BCP 47 pour les locales applicatives, gestion du sens d'écriture, formatage des nombres/dates/unités, tri et recherche adaptés; ne jamais utiliser la forme normalisée comme preuve d'identité.

Pour une référence sémantique, l'adaptateur diK résout : libellé exact préféré selon la politique de provenance → variante autorisée (dont `no`→`nb`, `mul` uniquement si générique applicable) → `en` en italique dans un affichage non anglais → absence explicite. Le résultat conserve identité complète, révision, langue demandée, langue effective, mode, type de valeur, provenance, statut et droits. La présence d'un alias ou d'une description ne vaut pas libellé préférentiel. L'anglais de repli n'est jamais stocké comme traduction locale. Une ressource non compilée, un accès refusé, une indisponibilité E/S et une véritable lacune ne sont pas synonymes. Les valeurs structurées (dates, mesures, coordonnées, références, identifiants, `novalue`/`somevalue`) ont leur propre rendu; on ne leur invente pas des mots. Le repli lexical ne s'applique pas aux phrases ou documents entiers : une réalisation absente bloque sa publication ou apparaît explicitement indisponible.

Les textes attestés, curatés, reconstruits, candidats et générés restent distincts; liens exacts de même sens réutilisables sans revue répétitive, homographes non assimilés. Les clés de cache et manifests épinglent identité, révisions, langue, politique, périmètre et version du dictionnaire. En mode public ou hors ligne, utiliser une projection autorisée, minimale, immuable; aucun accès direct à une base privée et aucune publication implicite. Les identifiants d'erreur, les décisions de sécurité et les calculs sont indépendants de leur formulation humaine.

## Critères d’acceptation du dépôt

Tester même mission, rôle et règle dans les langues disponibles.

Les ressources et tests de qualification de chaque langue sont indépendants; les tests de contrat ne certifient pas à eux seuls une langue ni une release.

## Documents propriétaires à lire

- `AGENTS.md`
- `README.md`
- `docs/ai/AI_CONTEXT.md`
- `docs/ai/INDEX.md`
- `docs/wiki/Integration-Contracts.md`
