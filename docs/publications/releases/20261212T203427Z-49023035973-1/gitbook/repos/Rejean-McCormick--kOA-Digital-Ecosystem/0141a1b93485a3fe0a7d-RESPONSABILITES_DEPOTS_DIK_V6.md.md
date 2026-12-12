<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/2-Technical-Reference/40-integration/multilingual/RESPONSABILITES_DEPOTS_DIK_V6.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: b3864082468617cef70cfcbb6365a952b7d1d18dd24f1e31bf83e6940188cd48 -->

# Responsabilités multilingues des dépôts

La matrice est une spécification de frontières, non une liste de connexions déployées. Voir [architecture de référence](ARCHITECTURE_MULTILINGUE_REFERENCE.md).

| Dépôt | Rôle | Partenaires logiques |
|---|---|---|
| ars-magna-defluens | Orchestration GF | SemantiK Architect, diK, WordBench, Runtime Orchestrator |
| BoKristal | Distribution de bibliothèques | Kristals, diK, Konstellation, Spek |
| editorial-figure-engine | Rendu éditorial | Spek, diK (via données d'entrée) |
| EncyK-Publication-Orchestrator | Orchestration de publication | EncyKlopedia, diK, SemantiK, Spek, Konstellation-Publisher |
| GF_Observatory | Observation GF | WordBench, Defluens, SemantiK |
| GF_RGL_AI_Compendium | Référentiel de grammaires | GF, WordBench, Defluens, diK |
| GF_Wordbench | Qualification GF | SemantiK, diK, Defluens, GF Observatory |
| Grammatical_Framework-Albanian | Grammaire spécifique sq | GF RGL, WordBench, diK |
| Inkuisite | Évaluation pédagogique | Ekole, Kristals, diK, SemantiK, Spek |
| Kamel | Composition de cartes et modules | Kristals, diK, Spek, Ekole |
| KeyFlow(formulaires) | Formulaires | diK, Spek (exports éditoriaux), IK selon contrat |
| KinCityV36 | Univers et scènes | diK (notions référencées), Konstellation (vues autorisées) |
| kOADiag | Diagnostic et preuves | ensemble C0 et liaisons inter-dépôts |
| Konnaxion-Universe-Worlds-Manager | Gestion de catalogue | Konnaxion Worlds, Konnaxion, diK si références |
| kor | Client de capture | IK, Orgo, diK, Kristals |
| KorDiag | Diagnostic et preuves | Kor, capture et contrats kor.surface |
| Kristal-GitHub-Bootstrap | Initialisation de dépôts | Kristal Framework, Kit, Manager |
| LevelUpDiag | Diagnostic et preuves | cible explicitement choisie, sans confondre les rapports Orgo |
| LevelUpDiag-Koali | Diagnostic et preuves | Koali (N00, N12, N14) |
| LevelUpDiag-Kristal-Navigation | Diagnostic et preuves | kristal-public et Konstellation-Light |
| LevelUpDiag_EncyK | Diagnostic et preuves | EncyK et ses versions de distribution |
| LevelUpDiag_Skope | Diagnostic et preuves | Skope |
| mediatheque-references | Instance de sources | Médiathèque, EncyKlopedia, diK |
| SemantiK_Phrase_Ops_Console | Opérations de phrases | SemantiK Architect, diK, WordBench |
| uckk-moodle | Campus Moodle | Ekole, Inkuisite, Kristals, Spek, diK via adaptateur |
| UCKK_Publisher | Publication Moodle | Moodle, Spek, UCKK Assets |
| UCKK_SecurityDiag | Diagnostic et preuves | Moodle, Publisher et sécurité UCKK |
| Univers-Cite-Catho | Marque et communication | UCKK, Spek (si export) |
| Akor | Coordination pédagogique | Ekole, Inkuisite, Kristals, diK |
| Arketype | Recettes de composition | Spek, Kristals, diK, SemantiK |
| Daat | Admission et mapping | IK, Kristals, diK, EncyKlopedia |
| diK | Autorité lexicale partagée | Wikidata, EncyKlopedia, Kristals, Framework, Konstellation, SemantiK, Spek |
| Ekole | Moteur pédagogique | Kristals, diK, Spek, SemantiK, Inkuisite |
| Iconik | Independent visual asset studio | Konstellation, Ekole; generic Encyk export |
| Ekole-Pastorale | Pack de contenus pastoraux | Ekole, Kristals, diK, Spek |
| Ekole-Quebec | Pack pédagogique Québec | Ekole, Kristals, diK, Spek |
| EncyKlopedia | Acquisition et preuves | Wikidata, L/S/F, GF, diK, Skope, Médiathèque |
| Grammatical-Framework-audit | Audit GF | GF, WordBench, Defluens, SemantiK |
| HomePage-initkoa.org | Communication publique | Spek, Konstellation-Light, diK via projection |
| initkoa-docs | Documentation publique | C0, Spek, Konstellation-Light |
| Interaction-Kernel | Transport typé | DaaT, applications propriétaires, diK |
| Karacter | Personnages narratifs | Kontexte, Ekole, diK, Spek |
| kOA-Digital-Ecosystem | Coordination C0 | Tous les produits propriétaires |
| kOA-Digital-Ecosystem-GitHub-Audit | Diagnostic et preuves | dépôts et preuves publiques kOA |
| kOA-Linux-Koali | Hôte de produits | Koali Spaces, Konfid, IK, applications |
| Koali-Control-Panel | Console de pilotage | Koali, Koali Spaces, LevelUpDiag |
| Koali-Scenario-Mosaic | Vitrine de scénarios | Koali, C0, Spek |
| Koali-Spaces | Composition de surfaces | Koali, produits, IK, diK via consommateurs |
| Kolor | Studio visuel | Karacter, Kontexte, Ekole |
| Kompiler | Compilation de Kristals | Framework, Kit, diK, Konstellation, Spek |
| Kompose | Composition pédagogique | Ekole, Kristals, diK, Spek |
| Konductor | Orchestration durable | IK, Konfid, diK, Spek selon tâches |
| Konfid | Sécurité et autorisations | IK, Koali, produits |
| Konnaxion | Réseau et mondes | Konnaxion Worlds, IK, Konfid, diK si références |
| Konnaxion-Capsule-Manager | Construction/admission de capsules | Konnaxion, KonnaxionDiag, Konfid |
| Konnaxion-Worlds | Packs Universe/World | Konnaxion, Manager, diK si références |
| KonnaxionDiag | Diagnostic et preuves | Konnaxion et preuves ReleaseSet |
| Konstellation | Exploration sémantique | Kristals, diK, Framework, Spek |
| Konstellation-Light | Lecture publique hors ligne | Konstellation-Publisher, kristal-public, diK, Kristals, Spek |
| Konstellation-Publisher | Projection et distribution | diK, Kristals, kristal-public, Konstellation-Light, Spek |
| Kontainer | Conditionnement d'artefacts | Kristals, Framework, Kit, diK |
| Kontexte | Situations pédagogiques | Ekole, Karacter, Kristals, diK, SemantiK |
| Kristal-Authoring-Kit | Édition et handoff | Framework, diK, Manager, Kristals |
| Kristal-Framework | Autorité des contrats | Kristals, Kit, diK, Manager, IK |
| Kristal-Integration-Pack | Fixtures d'interopérabilité | Framework, Kit, diK, Spek, Konstellation |
| Kristal-Manager | Inventaire et gouvernance | Kristals, Framework, Kit, diK, Spek |
| kristal-public | Surfaces publiques | Konstellation-Light, Publisher, Spek, Kristals, diK |
| KristalDiag | Diagnostic et preuves | builds et conformité Kristal |
| Kristalizer | Rapprochement de concepts | Wikidata, Framework, Kit, diK |
| LevelUpDiag-Orgo | Diagnostic et preuves | Orgo et interfaces mobiles |
| LevelUpDiag_SemantiK-Architect | Diagnostic et preuves | SemantiK Architect et contrats de réalisation |
| Mediatheque | Custodie des sources | Skope, EncyKlopedia, diK, Spek |
| Mediatheque-blank | Modèle d'instance | Médiathèque |
| Klinik | Clinical reasoning and private patient overlay | Kristal Pathologie, diK, SemantiK and Konstellation subject to authorization |
| MediKristal-LevelUpDiag- | Legacy engineering verification | Klinik compatibility unverified; no clinical certification |
| Orgo | Workflow et coordination | IK, Kor, Konfid, diK si concepts, Spek si rapport |
| Orgo-Worlds | Simulations | Orgo, Kristals, diK |
| SemantiK-Architect | Planification sémantique | Kristals, Framework, diK, GF, WordBench, Spek |
| SemantiK_Runtime_Orchestrator | Admission de runtimes | SemantiK, GF, WordBench, Defluens |
| SenTient | Réconciliation d'entités | Wikidata, diK, Kristalizer |
| Skope | Recherche et extraction | EncyKlopedia, Médiathèque, Wikidata, diK, Kristals |
| Spek | Composition et publication | Kristals, Arketype, diK, SemantiK, GF, Konstellation |
| UCKK-Assets | Corpus pédagogique et marque | UCKK, Moodle, Spek, Ekole |
| UCKK-Ops-Console | Opérations campus | Moodle, Publisher, Médiathèque |
