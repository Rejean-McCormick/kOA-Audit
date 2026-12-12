<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/2-Technical-Reference/40-integration/multilingual/CODE_A_METTRE_A_JOUR_MULTILINGUE.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: 9014a7b66b4f60f36eb76809acb5da13201812beb6a982ac94a0d23401c1c4cc -->

# Registre consolidé — adaptations du code multilingue

Inventaire de vérifications et travaux, pas un audit de code. Chaque dépôt contient `docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md`. Les P0 concernent la chaîne sémantique et de publication; les autres produits s’alignent ensuite selon leurs responsabilités. Les contrôles existants sont réutilisés avant tout nouveau développement.

| ID | Dépôt | Priorité | Écart documentaire / contrôle requis |
|---|---|---|---|
| ML-ARKETYPE | Arketype | P0 | Inspecter schémas et registre des recettes; vérifier qu'aucune clé de sélection ne dépend de la graphie. |
| ML-ARS-MAGNA-DEFLUENS | ars-magna-defluens | P0 | Les documents v0.11.2 attestent FR/EN candidates, pas une qualification des 14 ni une activation. |
| ML-DAAT | Daat | P0 | Vérifier enveloppes et profils; adapter les champs linguistiques par version sans altérer les règles d'admission. |
| ML-DIK | diK | P0 | Réserve alpha7 documentée; aucun rapport mondial attesté dans le corpus. Fédérer V5.7/L/S/F, exposer un lecteur compatible, qualifier réel et récupération ciblée. |
| ML-ENCYKLOPEDIA | EncyKlopedia | P0 | Index compact fr/en/mul non exhaustif linguistiquement; fédérer les index, V5.7 et exports sans nouveaux téléchargements inutiles. |
| ML-GF-WORDBENCH | GF_Wordbench | P0 | La qualification pratique documentée n'est pas une release humaine; examiner adaptateurs et manifests de preuves pour diK V6. |
| ML-INTERACTION-KERNEL | Interaction-Kernel | P0 | Vérifier profils/enveloppes versionnés et compatibilité; aucune dépendance diK obligatoire pour transport opaque. |
| ML-KOA-DIGITAL-ECOSYSTEM | kOA-Digital-Ecosystem | P0 | Actualiser le référentiel C0 et contrôler les contrats versionnés avec les propriétaires. |
| ML-KOMPILER | Kompiler | P0 | Inspecter formats et étapes de compilation pour absence de clés basées sur le texte. |
| ML-KONSTELLATION | Konstellation | P0 | Comparer lecteurs historiques, prévisualisation v11 et contrat de projection; brancher le lecteur diK V6 sans changer canon. |
| ML-KONSTELLATION-LIGHT | Konstellation-Light | P0 | ML6 et workflow source documentés; vérifier l'intégration au socle diK et les gates de publication sans présumer le déploiement. |
| ML-KONSTELLATION-PUBLISHER | Konstellation-Publisher | P0 | Vérifier manifests, projection de diK, métadonnées de langue et contrôle C4; publication non implicite. |
| ML-KRISTAL-AUTHORING-KIT | Kristal-Authoring-Kit | P0 | Vérifier contrat Kit/diK et migrations; préserver le pin Framework en vigueur. |
| ML-KRISTAL-FRAMEWORK | Kristal-Framework | P0 | Le contrat v11 documenté prescrit minting local et crosswalk indépendant; révision propriétaire nécessaire pour alignement numérique, ne pas altérer SPEC_LOCK. |
| ML-KRISTAL-INTEGRATION-PACK | Kristal-Integration-Pack | P0 | Vérifier packs de tests et compatibilité des pins, ajouter cas d'intégration alpha7/diK V6. |
| ML-KRISTAL-MANAGER | Kristal-Manager | P0 | Vérifier audits, lectures fédérées et vues locales; adapter aux résolutions diK V6 et aux révisions épinglées. |
| ML-KRISTAL-PUBLIC | kristal-public | P0 | Vérifier surface publique et contrôles de projection, préserver règles C4. |
| ML-SEMANTIK-ARCHITECT | SemantiK-Architect | P0 | Vérifier lexical contract lock, lecteur fédéré et language conformance; adapter les interfaces sous contrôle propriétaire, pas de patch runtime. |
| ML-SEMANTIK-RUNTIME-ORCHESTRATOR | SemantiK_Runtime_Orchestrator | P0 | Le handoff Defluens est documenté comme bloqué en lecture seule; inspecter critères d'admission et schémas. |
| ML-SKOPE | Skope | P0 | Vérifier Skope/EncyK rc1 et lecteurs locaux; ne pas redécompresser Wikidata si réserve diK suffit. |
| ML-SPEK | Spek | P0 | Les docs LANGUAGE_CHANNELS et SEMANTIK_INTEGRATION indiquent imports prototypes/fixtures et absence d'authentification runtime; prévoir vérification de preuves et liaison diK V6, conserver séparation des canaux. |
| ML-AKOR | Akor | P1 | Vérifier identifiants de missions et rendus de textes, sans modifier les règles pédagogiques. |
| ML-BOKRISTAL | BoKristal | P1 | Les spécifications de paquet, publisher et lecteur doivent être confrontées aux champs de langue effective et de provenance. |
| ML-EDITORIAL-FIGURE-ENGINE | editorial-figure-engine | P1 | Le README décrit YAML/JSON et templates; vérifier que le rendu prend en charge textes localisés et RTL sans transformer le sens. |
| ML-EKOLE | Ekole | P1 | Vérifier contrats de packs, portail et API pour références/locale et provenance. |
| ML-ICONIK | Iconik | P1 | Verify exported metadata and stable source references; do not regenerate images solely because the locale changes. |
| ML-EKOLE-PASTORALE | Ekole-Pastorale | P1 | Vérifier schémas des packs et variantes éditoriales; pas de traduction automatique de citations. |
| ML-EKOLE-QUEBEC | Ekole-Quebec | P1 | Vérifier contrats de pack et textes de cours; traduction éditoriale distincte des libellés diK. |
| ML-ENCYK-PUBLICATION-ORCHESTRATOR | EncyK-Publication-Orchestrator | P1 | La coordination v0.3.0a1 est en lecture seule; run-stage et réalisation GF Agriculture sont indiqués non livrés. |
| ML-GF-OBSERVATORY | GF_Observatory | P1 | Le README distingue les deux formats de preuve; vérifier l'interopérabilité du rapport de couverture. |
| ML-GF-RGL-AI-COMPENDIUM | GF_RGL_AI_Compendium | P1 | Dépôt documentaire; pas de moteur à inventer. Vérifier cohérence des procédures de qualification. |
| ML-GRAMMATICAL-FRAMEWORK-AUDIT | Grammatical-Framework-audit | P1 | Vérifier matrice d'audit et cohérence des codes exacts, pas de certification sur présence de fichiers. |
| ML-GRAMMATICAL-FRAMEWORK-ALBANIAN | Grammatical_Framework-Albanian | P1 | Le checkpoint rapporte 51/52 scénarios requis; conserver le cas C0369 dans la qualification, sans assimiler sq au profil de 14. |
| ML-HOMEPAGE-INITKOA-ORG | HomePage-initkoa.org | P1 | Vérifier chaînes et contenu statique, sans exposer diK privé. |
| ML-INITKOA-DOCS | initkoa-docs | P1 | Vérifier générateur et navigation, ne pas présenter un contenu traduit non relu comme version normative. |
| ML-INKUISITE | Inkuisite | P1 | Vérifier schémas examen, réponses, feedback et adaptateurs Moodle; le barème ne doit pas dépendre d'une chaîne localisée. |
| ML-KAMEL | Kamel | P1 | Le README est succinct; inspecter schémas et transformations, sans présumer une API stable. |
| ML-KARACTER | Karacter | P1 | Vérifier modèles de personnage et export des variantes; pas de traduction automatique des noms propres. |
| ML-KEYFLOW-FORMULAIRES | KeyFlow(formulaires) | P1 | Capture surtout documentaire; inspecter existence réelle des moteurs et projections avant développement. |
| ML-KINCITYV36 | KinCityV36 | P1 | Vérifier les dictionnaires de textes de scène et l'injection d'une locale dans le rendu, sans modifier la géométrie. |
| ML-KOA-DIGITAL-ECOSYSTEM-GITHUB-AUDIT | kOA-Digital-Ecosystem-GitHub-Audit | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-KOA-LINUX-KOALI | kOA-Linux-Koali | P1 | Vérifier profils hôte, admission et disponibilité de l'adaptateur; pas de changement de locks sans décision propriétaire. |
| ML-KOADIAG | kOADiag | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-KOALI-CONTROL-PANEL | Koali-Control-Panel | P1 | Vérifier chaînes UI et affichage d'états de langues. |
| ML-KOALI-SCENARIO-MOSAIC | Koali-Scenario-Mosaic | P1 | Corpus bilingue documenté; vérifier extension des langues et gabarits sans multiplier les scénarios. |
| ML-KOALI-SPACES | Koali-Spaces | P1 | Vérifier contrat Surface Layer et décisions LOCK/OPEN; adapter seulement avec ADR/tests propriétaires. |
| ML-KOLOR | Kolor | P1 | Vérifier chaînes bilingues existantes et extension des langues. |
| ML-KOMPOSE | Kompose | P1 | Vérifier ports/adaptateurs, formats et rendu des ressources multilingues. |
| ML-KONDUCTOR | Konductor | P1 | Documentation de conception; vérifier l'existence des exécuteurs, pas de fonction déployée présumée. |
| ML-KONFID | Konfid | P1 | Vérifier séparation messages/codes et admission des adaptateurs, pas d'altération de politiques. |
| ML-KONNAXION | Konnaxion | P1 | Vérifier surfaces, contrats de messages et catalogues. |
| ML-KONNAXION-CAPSULE-MANAGER | Konnaxion-Capsule-Manager | P1 | Vérifier manifests, UI, prévols; ne pas contourner le PEP. |
| ML-KONNAXION-UNIVERSE-WORLDS-MANAGER | Konnaxion-Universe-Worlds-Manager | P1 | Vérifier locale et libellés dans les vues de catalogue, sans créer d'effets supplémentaires. |
| ML-KONNAXION-WORLDS | Konnaxion-Worlds | P1 | Vérifier formats YAML et manifests, ne pas modifier les fixtures historiques. |
| ML-KONNAXIONDIAG | KonnaxionDiag | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-KONTAINER | Kontainer | P1 | Vérifier contrat de conteneur et compatibilité versionnée; pas de nouveau format concurrent. |
| ML-KONTEXTE | Kontexte | P1 | Vérifier studio, formats de situation et intégrations pédagogiques. |
| ML-KOR | kor | P1 | Inspecter contrats kor.surface, caches et client mobile; préserver autorisations et consentement. |
| ML-KORDIAG | KorDiag | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-KRISTAL-GITHUB-BOOTSTRAP | Kristal-GitHub-Bootstrap | P1 | Vérifier modèles et manifeste; ne pas ajouter une opération Git automatique. |
| ML-KRISTALDIAG | KristalDiag | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-KRISTALIZER | Kristalizer | P1 | Vérifier imports et staging, réutiliser le socle diK pour recherche d'alias. |
| ML-LEVELUPDIAG | LevelUpDiag | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-LEVELUPDIAG-KOALI | LevelUpDiag-Koali | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-LEVELUPDIAG-KRISTAL-NAVIGATION | LevelUpDiag-Kristal-Navigation | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-LEVELUPDIAG-ORGO | LevelUpDiag-Orgo | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-LEVELUPDIAG-ENCYK | LevelUpDiag_EncyK | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-LEVELUPDIAG-SEMANTIK-ARCHITECT | LevelUpDiag_SemantiK-Architect | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-LEVELUPDIAG-SKOPE | LevelUpDiag_Skope | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-MEDIATHEQUE | Mediatheque | P1 | Vérifier schémas et handoffs pour langue/provenance sans devenir autorité sémantique. |
| ML-MEDIATHEQUE-BLANK | Mediatheque-blank | P1 | Vérifier templates, pas de moteur séparé à implémenter. |
| ML-MEDIATHEQUE-REFERENCES | mediatheque-references | P1 | Le corpus est un modèle d'instance; aucune modification du moteur local ne doit être dupliquée ici. |
| ML-KLINIK | Klinik | P1 | Verify adapters, terminology, permissions and independent medical validation; no implied clinical certification. |
| ML-MEDIKRISTAL-LEVELUPDIAG | MediKristal-LevelUpDiag- | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-ORGO | Orgo | P1 | Vérifier locale de surface, textes des événements et adaptateurs; pas de centralisation des états dans diK. |
| ML-ORGO-WORLDS | Orgo-Worlds | P1 | Vérifier packs et métadonnées de langue, pas de réutilisation des fixtures comme données réelles. |
| ML-SEMANTIK-PHRASE-OPS-CONSOLE | SemantiK_Phrase_Ops_Console | P1 | Vérifier les exports du handoff et les contrôles de langue exacte. |
| ML-SENTIENT | SenTient | P1 | Prototype documenté; vérifier connecteurs et sortie de candidats vers diK/Kit, aucune promotion canonique implicite. |
| ML-UCKK-ASSETS | UCKK-Assets | P1 | Dépôt de contenu, pas de code à inventer; vérifier schémas et workflows éditoriaux. |
| ML-UCKK-MOODLE | uckk-moodle | P1 | Inspecter plugins et import de contenus versionnés; aucune publication ou accès VPS implicite. |
| ML-UCKK-OPS-CONSOLE | UCKK-Ops-Console | P1 | Vérifier chaînes, manifests et commandes déléguées, sans manipulation de base réelle. |
| ML-UCKK-PUBLISHER | UCKK_Publisher | P1 | Vérifier manifests et prévols, sans déploiement automatique. |
| ML-UCKK-SECURITYDIAG | UCKK_SecurityDiag | P1 | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-UNIVERS-CITE-CATHO | Univers-Cite-Catho | P1 | Capture de branding minimale; aucun moteur ni API à inférer. |

## Ordre de développement

1. diK, Framework, Kit, Manager : réserve, résolution, contrats et identité.
2. Konstellation, Publisher, Light, kristal-public : projections, navigation et droits.
3. SemantiK, GF/WordBench, Defluens, Arketype, Spek : chaîne de réalisation, composition et publication.
4. EncyKlopedia, Skope, Médiathèque : fédération et provenance.
5. IK/DaaT, Koali, produits spécialisés et diagnostics : propagation des contrats et qualification.

## Limites du corpus

Export `PARTIAL`, 70 exclusions; aucun fichier source exécutable inclus. Deux projets sans documents : LocalSnapshot/ekole-calendrier, LocalSnapshot/RepoSurveyor. Ils ne sont pas modifiés. Leur intégration doit être cadrée après réception de leurs sources.
