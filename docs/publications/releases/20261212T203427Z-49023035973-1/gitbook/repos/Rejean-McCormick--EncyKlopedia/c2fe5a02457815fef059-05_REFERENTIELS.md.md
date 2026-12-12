<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/05_REFERENTIELS.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: 141716a6ec4d76ad44524864072dc5b7b238175e3c6acf7387a87090015f148f -->

# 05 — Référentiels et bibliothèque commune

## 5.1 Contrats d'autorité et époques

| Ressource | Utilisation V9 | Frontière |
|---|---|---|
| UNESCO | 88 branches, 4 500 concepts au prévol, hiérarchies, labels, navigation | Pas une identité canonique ni une preuve |
| Wikidata | QID, types, arêtes et chronologie, résolution et routes | Contexte externe épinglé, pas d'admission de faits |
| Wikipédia | Textes de révisions originales, liens résolus, corpus | Sources attribuées, pas validation scientifique |
| Kristal Framework / Authoring Kit | Contrats et authority governance natifs | Ne pas inventer de KQ/KP/KA/KS |
| diK / GF / SemantiK | Formes lexicales, sens, canaux de réalisation | Pas de transfert d'autorité, ni export de lexical privé |
| Arketype / Spek / Konstellation / Koreograph / UCKK | Structures et projections | Pas de nouvelles assertions par composition |

Chaque version de référentiel est identifiée par manifestes, empreintes, époque, schéma et origine. Les index sont des représentations dérivées ; ils ne remplacent pas la source logique. Une mise à jour se fait explicitement, avec contrôle de compatibilité et invalidation des caches concernés. Les missions ouvertes conservent leur époque d'origine. Ne pas changer le sens d'un identifiant dans un lot déjà émis.

## 5.2 Catalogue UNESCO natif

Le catalogue embarque les identifiants de branches et concepts, libellés multilingues, relations hiérarchiques et mappings candidats avec provenance, à partir des référentiels natifs épinglés. Restituer les vrais libellés ; aucune équivalence Kristal déduite automatiquement d’un mapping UNESCO/Wikidata.

La classification multibranche doit être possible dans le catalogue complet. L'affectation du poste ne réduit pas la liste des facettes possibles d'une assertion pertinente. Tous les concepts de la branche pilotée sont admissibles par défaut ; une recherche volontairement ciblée doit être explicite, visible et temporaire, non un profil caché.

## 5.3 Sources locales et index

Le prévol confirme un index Wikidata déclaré complet et une recherche Q5 indexée. Les chemins connus sont documentés au chapitre 11 ; ne pas les considérer universels. Les adaptateurs consultent l'index compact et les mécanismes de récupération de révisions Wikipédia déjà disponibles, avec vérification de schéma/époque et recherche bornée. Préserver les métadonnées de licence et attribution ; les sources de référence ne sont pas recopiées dans chaque génération. Les liens Wikipédia résolus peuvent autoriser une identité précise par source ; les redirects, désambiguïsations et rapprochements douteux nécessitent une vérification distincte.

## 5.4 Bibliothèque V9

Un ZIP de contexte commun par conversation, compilé une seule fois par version et réutilisé dans les dix conversations. Il contient la charte de production V9, les règles épistémiques et sémantiques, un index consultable, les références natives épinglées et leurs limites, le catalogue utile, un guide de recherche et des exemples strictement fictifs. Le pack de mission contient le contrat et les données qui font autorité pour ce lot. La bibliothèque ne donne pas de droits supplémentaires au retour.

La bibliothèque contient les références natives qualifiées et leurs index de consultation. Ne pas confondre bibliothèque et patrimoine de connaissances. Pas de copie massive des bases lexicales diK privées, de mots/gloses non exportables ou d’identifiants de démonstration traités comme vrais. Maintenir les canaux GF qualifié et texte IA revu distincts.

Versionner la bibliothèque et les contrats indépendamment ; rendre la recherche locale légère, communiquer son hash dans les manifests et n'envoyer un nouveau contexte qu'en cas de version nécessaire. L'IA consulte les références selon le besoin, sans surcharge de lecture obligatoire avant chaque mission.
