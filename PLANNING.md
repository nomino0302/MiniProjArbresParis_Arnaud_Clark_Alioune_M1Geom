RÉPARTITION RÉELLE DES RÔLES ET OBJECTIFS DE L'ÉQUIPE
------------------------------------------------------

[ALYOUNE - Responsable ETL FME / Modélisation BDD / Sémiologie]
  - Concevoir et exécuter le workflow FME de nettoyage et d'harmonisation
    taxonomique (`traitement des données.fmw`).
  - Modéliser le schéma relationnel non spatial (`bdd mini projet.drawio`) et
    administrer la base sous pgAdmin.
  - Définir les choix sémiologiques des cartes thématiques (carte bivariée
    carbone x adaptation climatique, carte de ratio adaptés / non adaptés) et en
    démontrer la pertinence à l'équipe.
  --> Encadrer Clark et Arnaud sur FME et la lecture sémiologique.

[ARNAUD - Responsable Python / PostgreSQL / GitHub / Documentation]
  - Préparer le workspace, le dépôt GitHub, la gestion des branches et le
    `README.md`.
  - Développer les 6 scripts Python procéduraux (sans POO) : connexion via
    `.env`, filtrage spatial intra-muros (`GeoPandas`), création des tables
    PostgreSQL, importation transactionnelle par lots (`psycopg2`/`pandas`), et
    création des 4 vues bilans SQL (`main.py`, `connexion_bdd.py`,
    `traitements_donnees.py`, `creation_bdd.py`, `ajout_donnees_bdd.py`,
    `analyse_donnees.py`).
  - Utiliser l'IA générative en appui pour repérer les synonymes botaniques et
    structurer les vues SQL.
  --> Encadrer Alyoune et Clark sur Python, Git et la structure PostgreSQL.

[CLARK - Responsable Planification / Pytest / Analyse R / QGIS / Rapport]
  - Construire le planning agile et le diagramme de Gantt du projet.
  - Rédiger et exécuter la suite de tests automatisés `pytest`
    (`tests_SQL_bdd.py`) pour auditer la base PostgreSQL (reprise de la tâche
    initialement prévue pour Arnaud).
  - Réaliser l'analyse statistique et les graphiques sous R (`tidyverse`,
    `ggplot2`) à la place de Python/Matplotlib pour optimiser le temps et
    équilibrer la charge de travail.
  - Produire et mettre en page les cartes thématiques sous QGIS (densité,
    bivariée, fiabilité / ratio).
  - Rédiger le rapport synthétique et intégrer les diagrammes UML.

2. RITUELS AGILES & COMMUNICATION (Discord / WhatsApp / Git)
------------------------------------------------------------
Rituels maintenus :
  1. Sprint Planning  : 15 min - Discord <==> lancement et ajustement de chaque sprint.
  2. Daily Async      : Tous les 2 jours (10 min visio) <==> "Fait / À faire / Blocage".
  3. Démos & Transfert de compétences :
     présentation des réalisations de chacun (FME, Python, QGIS/R) pour assurer
     une compréhension globale du projet, bien que le calendrier court ait
     limité la formation approfondie entre spécialités.

================================================================================
         PLANNING RÉEL & GESTION DE PROJET (4 DÉC. - 14 DÉC. 2026)
================================================================================

=== SPRINT 1 : CADRAGE, NETTOYAGE FME & BDD (V04 - L07) ===

[Vendredi 4 déc. - 2h00 | Discord] -> MEETING 1 : Kick-off & Avance FME
* Cadrage, validation des tâches et initialisation du dépôt GitHub.
* ALYOUNE (avance majeure) : Finalise dès le 4 décembre l'intégralité du flux
  de nettoyage FME (`traitement des données.fmw`, 25 s d'exécution, 220 279
  arbres traités, 5 règles de synonymie botanique) et génère les tables propres
  (`arbres_paris_clean`, `arboclimat_essence_clean`).
* ARNAUD : Prépare l'environnement Python (`.venv`, `requirements.txt`, `.env`),
  la documentation Git (`README.md`) et la structure des scripts d'import.
* Réallocation actée : Clark reprend la tâche des tests SQL sous Pytest afin de
  soulager Arnaud sur le backend.

--- (Week-end du 5-6 déc.) ---

[Lundi 7 déc. - 1h30 | Discord] -> Finalisation S1 & MEETING 2
* ARNAUD : Finalise le filtrage spatial intra-muros (`GeoPandas` -> 194 104
  arbres), la création des tables PostgreSQL et l'importation transactionnelle.
* ALYOUNE : Modélise le schéma relationnel (`bdd mini projet.drawio`) et
  vérifie les données sous pgAdmin.
* CLARK : Initie le script Pytest (`tests_SQL_bdd.py`) et le fond de carte Paris.
* MEETING 2 : Revue S1 + Présentation du flux FME et de la structure BDD.
  - DEADLINE S1 : BDD PostgreSQL opérationnelle et push sur Git.


=== SPRINT 2 : VUES SQL, ARBITRAGE R & CARTOGRAPHIE QGIS (M08 - J10) ===

[Mardi 8 déc. - 1h30]
- ARNAUD : Développe `analyse_donnees.py` pour matérialiser les 4 vues bilans
  SQL (`bilan_par_arrondissement`, `bilan_par_espece`, `bilan_par_type_espace`,
  `bilan_paris`) avec le seuil de résilience à 3,5/5.
- ALYOUNE : Définit et justifie la pertinence sémiologique des cartes (carte
  bivariée carbone x adaptation, ratio adaptés / non adaptés).
- CLARK : Prépare les couches géographiques et l'arborescence QGIS.

[Mercredi 9 déc. - 2h00]
- ARBITRAGE TECHNIQUE : Abandon de Matplotlib (Python) au profit de R
  (`ggplot2`) pour l'analyse statistique, afin de gagner du temps et valoriser
  la maîtrise de R par Clark pendant qu'Arnaud finalise le backend.
- CLARK : Développe `analyse statistique.R` à partir de
  `bilan_par_arrondissement.csv` (tableau descriptif, répartition, bilan
  divergent, boîtes à moustaches, histogrammes, régression linéaire) et avance
  les 3 cartes QGIS.
- ARNAUD : Finalise et documente les scripts Python et le `README.md`.

[Jeudi 10 déc. - 1h00 | Discord] -> Finalisation S2 & MEETING 3
- CLARK : Finalise les planches graphiques R et les mises en page QGIS
  (densité/effectifs, bivariée, fiabilité / ratio).
- ALYOUNE : Appuie la lecture cartographique et la validation des rendus.
- MEETING 3 : Revue S2 + Présentation des scripts Python et des résultats R/QGIS.
  - DEADLINE S2 : Tous les scripts, vues SQL, graphiques R et cartes QGIS prêts.


=== SPRINT 3 : RECETTE PYTEST & FREEZE DU CODE (V11) ===

[Vendredi 11 déc. - 2h00 | Discord] -> Recette & MEETING 4 (Freeze du Code)
* CLARK : Exécute la suite `tests_SQL_bdd.py` (8 tests) :
  - 6 PASSED (volumétrie, unicité PK, absence de NULL critiques, bornes,
    jointure >= 60 %, temps de requête < 0,5 s).
  - 2 FAILED identifiés et documentés honnêtement (absence d'index B-tree sur
    `jointure_espece` et `arrondissement`, `Seq Scan` en 20,35 ms).
* ALYOUNE & ARNAUD : Vérification globale du pipeline FME -> Python -> BDD.
* MEETING 4 : Audit final & Freeze du Code (correctif d'indexation reporté en v2).


=== PHASE FINALE : LIVRABLES & ORAL (V11 - L14) ===

[Vendredi 11 déc. - 1h00 | Discord] -> Livrables Non-Informatiques
- CLARK (rédaction principale), ALYOUNE & ARNAUD :
  - Assemblage du rapport synthétique (méthodologie, 2 diagrammes UML,
    graphiques R, cartes QGIS, limites, recommandations urbaines).
  - Finalisation du diaporama (`DiapoMiniProjetM1Geom_Arnaud_Alioune_Clark.pdf`).

--- (Week-end du 12-13 déc.) ---

[Lundi 14 déc. - 1h00 | Discord] -> Entraînement Oral Jury
- Répartition équilibrée du temps de parole sur les pôles FME, Python/BDD et
  QGIS/R.
- Filages chronométrés et simulation de questions du jury (dont les 2 tests
  Pytest en échec, le basculement vers R et le paradoxe carbone-résilience)...

================================================================================
                        DIAGRAMME DE GANTT 
================================================================================
Tâche / Activité            | Resp.   | V04 | L07 | M08 | M09 | J10 | V11 | L14 |
----------------------------|---------|-----|-----|-----|-----|-----|-----|-----|
MEETING 1 + Init GitHub/env | Tous    | ███ |     |     |     |     |     |     |
Nettoyage FME (terminé J1)  | Alyoune | ███ |     |     |     |     |     |     |
BDD PostgreSQL & Import Py  | Arnaud  |     | ███ |     |     |     |     |     |
[MEETING 2 : Démo FME/BDD]  | Tous    |     | ◆◆ |     |     |     |     |     |
4 Vues SQL & Fond SIG       | Arn/Cla |     |     | ███ |     |     |     |     |
Sémiologie cartes           | Alyoune |     |     | ██  |     |     |     |     |
Arbitrage R + Graphiques R  | Clark   |     |     |     | ███ |     |     |     |
Cartes QGIS (3 cartes)      | Clark   |     |     |     | ███ | ██  |     |     |
[MEETING 3 : Revue S2]      | Tous    |     |     |     |     | ◆◆  |    |     |
Tests Pytest (6 OK / 2 KO)  | Arn/Cla |     |     |     |     |     | ██  |     |
[MEETING 4 : Audit & Freeze]| Tous    |     |     |     |     |     | ◆◆ |     |
Rapport, UML & Diaporama    | Tous    |     |     |     |     |     | ███ |     |
Préparation Oral Jury       | Tous    |     |     |     |     |     |     | ◆◆ |
----------------------------|---------|-----|-----|-----|-----|-----|-----|-----|
Légende : ██ = Travail actif | ◆◆ = Meeting / Deadline majeure (WE exclus)
================================================================================

================================================================================
                              BILAN D'EXÉCUTION
================================================================================
- Avance clé : Livraison du workflow FME dès le 04/12, débloquant le Sprint 1.
- Réallocation 1 : Transfert des tests Pytest d'Arnaud vers Clark.
- Réallocation 2 : Basculement des graphiques statistiques de Matplotlib (Python)
  vers R pour tenir les délais tout en exploitant les forces de chacun.
- État au Freeze (11/12) : Chaîne FME -> Python -> PostgreSQL -> R / QGIS
  pleinement opérationnelle sur 194 104 arbres intra-muros ; 6/8 tests Pytest
  validés, 2 optimisations d'indexation documentées pour une version 2.
