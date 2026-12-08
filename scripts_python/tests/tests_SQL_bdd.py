import time
import sys
from pathlib import Path
import pytest


# Permet d'importer la connexion depuis le dossier scripts_python
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from connexion_bdd import connexion_bdd
from traitements_donnees import essences_arbres, inventaire_arbres

TABLE_ARBRES = "arbres"
TABLE_ARBO = "essence_arboclimat"


# Ouvre une connexion PostgreSQL partagée pour tous les tests.
@pytest.fixture(scope="module")
def curseur():
    conn = connexion_bdd()
    cur = conn.cursor()
    yield cur
    cur.close()
    conn.close()


# controle la bdd


def test_volumetrie_tables(curseur):
    # Compare la base aux données après traitement et filtrage
    nb_arbres_attendu = len(inventaire_arbres())
    nb_arbo_attendu = len(essences_arbres())
    curseur.execute(f"SELECT COUNT(*) FROM {TABLE_ARBRES};")
    nb_arbres = curseur.fetchone()[0]

    curseur.execute(f"SELECT COUNT(*) FROM {TABLE_ARBO};")
    nb_arbo = curseur.fetchone()[0]

    assert nb_arbres == nb_arbres_attendu, (
        f"Attendu {nb_arbres_attendu}, trouvé {nb_arbres}"
    )
    assert nb_arbo == nb_arbo_attendu, f"Attendu {nb_arbo_attendu}, trouvé {nb_arbo}"


def test_unicite_cles_primaires(curseur):
    # absence de doublons sur id base et taxon
    curseur.execute(f"SELECT COUNT(*) - COUNT(DISTINCT id_base) FROM {TABLE_ARBRES};")
    doublons_arbres = curseur.fetchone()[0]

    curseur.execute(f"SELECT COUNT(*) - COUNT(DISTINCT taxon) FROM {TABLE_ARBO};")
    doublons_arbo = curseur.fetchone()[0]

    assert doublons_arbres == 0, f"{doublons_arbres} doublons sur id_base"
    assert doublons_arbo == 0, f"{doublons_arbo} doublons sur taxon"


def test_absence_valeurs_nulles_critiques(curseur):
    # aucune colonne indispensable aux calculs ne contient de null
    curseur.execute(f"""
        SELECT COUNT(*) FROM {TABLE_ARBRES}
        WHERE id_base IS NULL
           OR arrondissement IS NULL;
    """)
    assert curseur.fetchone()[0] == 0, f"Valeurs NULL trouvées dans {TABLE_ARBRES}"

    curseur.execute(f"""
        SELECT COUNT(*) FROM {TABLE_ARBO}
        WHERE taxon IS NULL
           OR stockage_carbone IS NULL;
    """)
    assert curseur.fetchone()[0] == 0, f"Valeurs NULL trouvées dans {TABLE_ARBO}"


def test_bornes_indicateurs_et_dimensions(curseur):
    # cohérence des notes Arboclimat et des dimensions des arbres
    curseur.execute(f"""
        SELECT COUNT(*) FROM {TABLE_ARBO}
        WHERE stockage_carbone < 1 OR stockage_carbone > 5;
    """)
    assert curseur.fetchone()[0] == 0, "stockage_carbone hors de [1, 5]"

    curseur.execute(f"""
        SELECT COUNT(*) FROM {TABLE_ARBO}
        WHERE resilience_essence IS NOT NULL
          AND (resilience_essence < 0 OR resilience_essence > 5);
    """)
    assert curseur.fetchone()[0] == 0, "resilience_de_l_essence hors de [0, 5]"

    curseur.execute(f"""
        SELECT COUNT(*) FROM {TABLE_ARBRES}
        WHERE circonference_en_cm < 0 OR hauteur_en_m < 0;
    """)
    assert curseur.fetchone()[0] == 0, "Dimensions négatives dans arbres_paris"


def test_taux_correspondance_jointure(curseur):
    # croisement jointure_espece = taxon dépasse 60 %.
    curseur.execute(f"""
        SELECT COUNT(*), COUNT(e.taxon)
        FROM {TABLE_ARBRES} a
        LEFT JOIN {TABLE_ARBO} e
          ON LOWER(TRIM(a.jointure_espece)) = LOWER(TRIM(e.taxon));
    """)
    total, correspondances = curseur.fetchone()
    taux = (correspondances / total) * 100

    print(
        f"\n[INFO] Correspondance taxonomique : {taux:.2f}% ({correspondances}/{total})"
    )
    assert taux >= 60.0, f"Taux de correspondance trop faible : {taux:.2f}%"


# vitesse SQL et optimisation


def test_presence_index_sql(curseur):
    # présence des index sur les colonnes de jointure et d'agrégation
    curseur.execute(
        """
        SELECT indexdef
        FROM pg_indexes
        WHERE tablename IN (%s, %s);
    """,
        (TABLE_ARBRES, TABLE_ARBO),
    )

    index_definitions = " ".join(row[0].lower() for row in curseur.fetchall())

    assert "jointure_espece" in index_definitions, (
        "Index manquant sur arbres_paris(jointure_espece)"
    )
    assert "arrondissement" in index_definitions, (
        "Index manquant sur arbres_paris(arrondissement)"
    )


def test_temps_execution_requete_principale(curseur):
    # calcule le temps d'exécution de l'agrégation CO2/résilience (seuil max : 0,5 s)
    requete = f"""
        SELECT
            a.arrondissement,
            COUNT(*) AS nb_arbres,
            SUM(e.stockage_carbone) AS score_carbone_total,
            ROUND(AVG(e.resilience_essence)::numeric, 2) AS resilience_moyenne
        FROM {TABLE_ARBRES} a
        INNER JOIN {TABLE_ARBO} e
            ON a.jointure_espece = e.taxon
        GROUP BY a.arrondissement
        ORDER BY score_carbone_total DESC;
    """
    debut = time.perf_counter()
    curseur.execute(requete)
    lignes = curseur.fetchall()
    duree = time.perf_counter() - debut

    print(
        f"\n[PERF] Requête agrégée exécutée en {duree:.4f} s ({len(lignes)} arrondissements)"
    )
    assert len(lignes) > 0, "Aucun résultat retourné"
    assert duree < 0.5, f"Requête trop lente ({duree:.4f} s)"


def test_explain_analyze_index(curseur):
    # via EXPLAIN ANALYZE que PostgreSQL utilise bien un index
    curseur.execute(f"""
        EXPLAIN (ANALYZE, FORMAT TEXT)
        SELECT id_base, jointure_espece, hauteur_en_m
        FROM {TABLE_ARBRES}
        WHERE arrondissement = 'PARIS 17E ARRDT';
    """)
    plan = "\n".join(row[0] for row in curseur.fetchall())
    print(f"\n[EXPLAIN ANALYZE]\n{plan}")

    assert "Index Scan" in plan or "Bitmap Index Scan" in plan, (
        "PostgreSQL fait un Seq Scan complet au lieu d'utiliser l'index."
    )
