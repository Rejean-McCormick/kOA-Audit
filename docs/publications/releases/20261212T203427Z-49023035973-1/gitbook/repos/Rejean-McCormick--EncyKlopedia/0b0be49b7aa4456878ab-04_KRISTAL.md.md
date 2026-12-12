<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/04_KRISTAL.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: efeba694ba2e33aa4ecaf5bb9f293621e72ec09dec83166367c406142364b737 -->

# 04 — Assertions Kristal, preuves et maturation

## 4.1 Autorité

EncyK est un producteur d'assertions documentaires privées. Kristal Framework et Authoring Kit définissent leurs propres contrats d'identité, d'assertion, de source, de validation et d'autorité. KQ/KP ne sont ni des QID/PID ni des mots ; KA/KS relèvent des assertions et sources dans les contrats natifs. Aucun identifiant EncyK n'est promu automatiquement vers ces namespaces. Une projection ou une compilation ne constitue pas une admission canonique.

Séparer intégrité des octets, authenticité, autorité, validation structurelle, vérité factuelle et autorisation de publication. Les résultats IA restent des propositions. Une citation exacte démontre une présence dans un texte, pas la validité scientifique de l'interprétation.

## 4.2 Forme de l'empreinte

Une assertion doit conserver le référent, la relation, l'objet, la portée et l'énoncé autonome. Les types de base sont text, number, boolean, date, entity. Préférer l'identité et le typage précis lorsqu'ils sont étayés ; éviter de déformer une assertion riche pour respecter un type étroit. Pour une mesure : conserver unité, méthode, approximation, intervalle, conditions et valeur originale selon le contrat. Une absence de valeur n'est ni zéro ni false. Pour une attribution : distinguer ce qu'un auteur affirme d'une vérité établie. Pour une relation : ne pas confondre cause, corrélation, succession, classe, instance, partie et appartenance. Les qualificatifs font partie du sens, pas du libellé du prédicat.

Le prédicat de travail doit être descriptif et stable ; préférer un terme du lexique adapté. Il n'est pas un KP approuvé. Si aucun ne convient, utiliser un libellé stable compatible avec le contrat, sans invention d'alignement canonique. Une proposition ne doit pas être découpée artificiellement pour atteindre un volume. Les nuances de modalité, désaccord, portée, exceptions et conditions restent attachées à l'assertion.

## 4.3 Identité exacte et collisions

Conserver le premier acquis en cas de collision exacte. Ne pas remplacer des faits automatiquement. Le registre utilise une empreinte déterministe sur sujet interne, prédicat, objet typé, contexte et énoncé, indépendante du numéro de poste, de la facette et de la source. La canonisation JSON et l'algorithme sont versionnés ; ne pas normaliser approximativement des unités, dates ou chaînes. Vérifier les collisions de hash en comparant les données logiques. Une occurrence distingue chaque fait réellement acquis par une mission ; un rejeu du même retour ne crée pas une occurrence supplémentaire.

| Cas | Action |
|---|---|
| Assertion identique, même preuve | Garder l'assertion et la preuve ; ajouter seulement une occurrence nouvelle de mission |
| Assertion identique, autre source | Ajouter la preuve et l'occurrence |
| Assertion identique, autre branche | Ajouter la facette valide, sans copier l'assertion |
| Formulation différente | Conserver séparément, signal éventuel pour maturation |
| Sources contradictoires | Conserver les deux observations et leurs contextes |
| Même label, identité douteuse | Ne pas fusionner |
| Rejeu de retour identique | Rendre le reçu existant, sans effet additionnel |

Ce choix n'est pas une équivalence sémantique générale. La priorité du premier acquis est opérationnelle, non épistémique. La maturation pourra proposer des groupes, distinctions ou alignements, sans destruction des preuves ni modification rétroactive de la matière originale.

## 4.4 Sources, preuves, couverture

Une révision source est identifiée par origine/page/révision et hash du texte exact. Les offsets sont des positions Unicode selon la convention du contrat ; les localisateurs affichés doivent être recalculables sur le texte livré. La citation exacte et contiguë doit soutenir l'assertion et ses qualifications, pas seulement contenir un mot. Le SDK peut retrouver une citation unique ; en cas de plusieurs occurrences, l'IA ou la mission doit désambiguïser. Ne pas réparer une citation en inventant du texte.

Conserver séparément la preuve (citation, emplacement et source), l'occurrence d'acquisition (mission, retour et fait), l'origine du build (versions, paramètres, hash) et l'éventuelle publication future. Les états de couverture déclarés par l'IA ne sont pas une mesure d'exhaustivité. La contre-analyse indépendante pourra signaler des omissions ou erreurs, mais pas remplacer silencieusement les assertions.

## 4.5 Maturation distincte

Le chantier de maturation est volontairement séparé de l'acquisition rapide : recherche de variantes, contradictions, normalisation, vérification scientifique, alignements KQ/KP, admission et publication selon autorité explicite. Toute proposition de rapprochement doit être réversible et traçable. La correction ne supprime pas la source d'origine. L'acquisition enregistre exclusivement des assertions `DRAFT` privées ; la maturation et l'admission sont des workflows distincts, soumis à leurs autorités. Une branche enrichie ou un audit sans erreur n'autorise pas la publication.
