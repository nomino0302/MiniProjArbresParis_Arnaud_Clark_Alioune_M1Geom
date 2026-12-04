RÉPARTITION DES RÔLES ET OBJECTIFS DE L'ÉQUIPE
----------------------------------------------

[ALYOUNE - Responsable FME / PostgreSQL / BDD]
  - Modéliser la base de données relationnelle non spatiale.
  - Implémenter la BDD sous PostgreSQL.
  - Construire les flux FME pour nettoyer, harmoniser et préparer les données.
  - Contrôler l'intégrité des données en base et optimiser les requêtes SQL.
  --> Encadrer Clark et Arnaud sur FME (session pratique + démo expliquée).

[ARNAUD - Responsable Python / Analyses / Tests] 
  - Développer le script Python d'importation en BDD via Psycopg2.
  - Développer les algorithmes de calcul (stockage CO2, robustesse climatique,
    statistiques par arrondissement/type d'espace) avec NumPy et GeoPandas.
  - Mettre en place les tests unitaires et de qualité des données avec Pytest.
  --> Encadrer Alyoune et Clark sur Python (session pratique + démo expliquée).

[CLARK - Responsable Excel / Support / Cartographie / Livrables]
  - Pré-exploration des fichiers bruts sous Excel.
  - Assistance à la mise en forme des tableaux de correspondance des espèces.
  - Prise en main de QGIS : import des exports d'Arnaud <==> cartographique.
  - Générer les tableaux synthétiques et catégorisations exportés pour QGIS.
  - Coordination des livrables non-informatiques (trame du rapport, slides,
    bibliographie).

2. RITUELS AGILES & COMMUNICATION (Discord / WhatsApp / Git)
------------------------------------------------------------
Rituels obligatoires :
  1. Sprint Planning  : 15 min - Discord <==> lancement de chaque sprint.
  2. Daily Async : Tous les 2 jours (10 minutes visio) <==> "Fait / À faire / Blocage".
  3. Démos & Transfert de compétences (Obligatoire) :
     présentation des codes réalisation de chacun à l'équipe pour que
     les 3 membres maîtrisent 100% du projet le jour du jury.

================================================================================
         PLANNING D'ORGANISATION & GESTION DE PROJET (LUNDI - VENDREDI)
================================================================================

=== SPRINT 1 : CADRAGE, NETTOYAGE & BDD (3h30) ===

[Vendredi 4 déc. - 2h00 | Discord] -> MEETING 1 : Kick-off & Sprint Planning 
* 0h30 : Cadrage, validation des tâches et initialisation des branches Git.
* 1h30 : Lancement des travaux :
  - Clark + Alyoune : Liste les anomalies Excel (espèces manquantes, valeurs
                      nulles). Crée le schéma PostgreSQL + début du workbench
                      FME de nettoyage.
  - Arnaud          : Prépare l'environnement Python (venv, psycopg2, numpy,
                      geopandas, pytest) et le squelette du script d'import.

--- (Week-end du 5-6 déc.) ---

[Lundi 7 déc. - 1h30 | Discord] -> Finalisation S1 & MEETING 2
* 1h00 : Travail technique :
  - Alyoune : Finalise le nettoyage FME et génère les tables propres.
  - Arnaud  : Finalise le script Python d'importation en base PostgreSQL.
  - Clark   : Assiste Alyoune en vérifiant la correspondance des noms d'espèces.
* 0h30 : MEETING 2 : Revue S1 + Formation FME
  - DEADLINE S1 : BDD PostgreSQL opérationnelle et push sur Git.
  - Présentation obligatoire d'Alyoune (15 min) : Explication du flux FME et de
    la structure PostgreSQL.


=== SPRINT 2 : ANALYSES PYTHON & CARTOGRAPHIE QGIS (4h30) ===

[Mardi 8 déc. - 1h30]
- Arnaud  : Code les calculs de stockage CO2 (total, par espèce, par
            arrondissement) avec NumPy / Psycopg2.
- Alyoune : Écrit les vues SQL / requêtes d'agrégation pour soulager Python et
            vérifie la cohérence des jointures Arboclimat <-> Arbres Paris.
- Clark   : Prépare le fond de carte Paris (arrondissements/quartiers) sur QGIS
            et initialise la structure du rapport.

[Mercredi 9 déc. - 2h00]
- Arnaud  : Code l'analyse de robustesse climatique (proportion d'essences
            adaptées/non adaptées par zone et type d'espace) + exports QGIS.
- Alyoune : Contrôle qualité des résultats statistiques (croisement SQL vs Py).
- Clark   : Reçoit les exports CSV/GeoJSON, teste l'import QGIS et commence
            les cartes thématiques (symbolisation CO2 et robustesse).

[Jeudi 10 déc. - 1h00 | Discord] -> Finalisation S2 & MEETING 3
* 0h30 : Finalisation :
  - Clark   : Finalise les cartes thématiques sous QGIS avec l'appui d'Alyoune.
  - Arnaud  : Finalise et commente tous les scripts Python .
* 0h30 : MEETING 3 : Revue S2 + Formation Python
  - DEADLINE S2 : Tous les scripts, exports et cartes QGIS sont terminés.
  - Présentation obligatoire d'Arnaud (15 min) : Explication ligne par ligne des
    scripts Python (Psycopg2, NumPy, GeoPandas).


=== SPRINT 3 : TESTS & VÉRIFICATION GLOBALE (2h00) ===

[Vendredi 11 déc. - 2h00 | Discord] -> Recette & MEETING 4 (Freeze du Code)
* 1h00 : Tests techniques :
  - Arnaud  : Rédige et exécute la suite de tests Pytest (intégrité des calculs,
              non-régression, gestion des valeurs nulles).
  - Alyoune : Test complet de réexécution (FME -> PostgreSQL -> Python).
  - Clark   : Vérifie la lisibilité des cartes QGIS (légendes, titres, sources).
* 1h00 : MEETING 4 : Audit Final & Freeze du Code
  - DEADLINE TECHNIQUE : Plus aucune modification de code après ce point.
  - Exécution complète du pipeline de A à Z devant toute l'équipe.
  - Quiz rapide entre membres pour vérifier que chacun sait expliquer FME,
    PostgreSQL, Python et QGIS.


=== PHASE FINALE : LIVRABLES & ORAL (2h00) ===

[Vendredi 11 déc. - 1h00 | Discord] -> Livrables Non-Informatiques
- Clark + Alyoune + Arnaud :
  - Assemblage du rapport synthétique (méthodologie, UML, résultats, limites,
    recommandations urbaines).
  - Finalisation des slides de présentation et de la bibliographie.
- DEADLINE LIVRABLES : Vendredi 11 décembre au soir (tout est poussé sur Git).

--- (Week-end du 12-13 déc.) ---

[Lundi 14 déc. - 1h00 | Discord] -> entrainement à la Préparation Oral Jury
- Répartition équilibrée du temps de parole (chacun présente sa partie +
  montre sa compréhension des autres briques).
- 2 filages chronométrés + simulation de questions pièges du jury.

================================================================================
                                DIAGRAMME DE GANTT
================================================================================
Tâche / Activité            | Resp.  | V04 | L07 | M08 | M09 | J10 | V11 | L14 |
----------------------------|--------|-----|-----|-----|-----|-----|-----|-----|
MEETING 1 + Init & Audit    | Tous   | ███ |     |     |     |     |     |     |
FME, PostgreSQL & Import Py | Tous   |     | ██  |     |     |     |     |     |
[MEETING 2 : Démo FME/BDD]  | Tous   |     | ◆◆  |     |     |     |     |     |
Calculs CO2, SQL & Fond SIG | Tous   |     |     | ███ |     |     |     |     |
Robustesse, Exports & Cartes| Tous   |     |     |     | ███ |     |     |     |
Finalisation + [MEETING 3]  | Tous   |     |     |     |     | ██◆ |     |     |
Tests Pytest & Vérif (1h)   | Tous   |     |     |     |     |     | ██  |     |
[MEETING 4 : Audit & Freeze]| Tous   |     |     |     |     |     | ◆◆  |     |
Rapport, Slides & Biblio    | Tous   |     |     |     |     |     | ██  |     |
Préparation Oral Jury (1h)  | Tous   |     |     |     |     |     |     | ◆◆◆ |
----------------------------|--------|-----|-----|-----|-----|-----|-----|-----|
Légende : ██ = Travail actif | ◆◆ = Meeting / Deadline majeure (WE exclus)
================================================================================



================================================================================
                              Avancée du projet
================================================================================

Jour 04/12 : l'ensemble de tache d'Alyoune on été réaliser. 

(arbre = concaténation [genre + espèce] ==> taxon {clef de jointure + clef primaire} )
(utliser les table clean pour faire le Test)

	--> clark : Contrôler l'intégrité des données en base et optimiser les requêtes SQl (via PyTest) 
  --> Arnaud : Script d'importation fait un  script Python utilisant psycopg2/Panda pour charger automatiquement les données nettoyées dans PostgreSQL
             : Calculs de séquestration carbone avex avec NumPy/psycopg2 les algorithmes calculant le stockage total de $CO_2$ de Paris, par espèce et par arrondissement.