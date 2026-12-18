"""Prépare les bilans demandés dans le projet"""

from connexion_bdd import connexion_bdd


# Note minimale de résilience sur 5
SEUIL_RESILIENCE_ADAPTEE = 3.5


def creer_vues():
    """Crée les quatre bilans utilisés dans QGIS"""
    if not 0 <= SEUIL_RESILIENCE_ADAPTEE <= 5:
        print("Le seuil de résilience doit être compris entre 0 et 5")
        return

    # Indicateurs carbone
    # NULLIF(a, b) renvoie NULL si a = b
    carbone = """
        COUNT(*) AS nb_arbres,
        COUNT(e.stockage_carbone) AS nb_arbres_avec_note_carbone,
        ROUND(100.0 * COUNT(e.stockage_carbone) / NULLIF(COUNT(*), 0), 2)
            AS taux_couverture_carbone,
        SUM(e.stockage_carbone) AS score_carbone_total,
        ROUND(AVG(e.stockage_carbone), 2) AS note_carbone_moyenne
    """

    # Indicateurs de robustesse
    # COUNT FILTER (WHERE ...) : compte parmi les lignes selectionnées
    robustesse = """
        COUNT(*) FILTER (WHERE e.resilience_essence >= %(seuil)s) AS nb_arbres_adaptes,
        COUNT(*) FILTER (WHERE e.resilience_essence < %(seuil)s) AS nb_arbres_non_adaptes,
        COUNT(*) FILTER (WHERE e.resilience_essence IS NULL) AS nb_arbres_non_evalues,
        ROUND(100.0 * COUNT(*) FILTER (WHERE e.resilience_essence >= %(seuil)s)
              / NULLIF(COUNT(e.resilience_essence), 0), 2) AS pct_arbres_adaptes_parmi_evalues,
        COUNT(DISTINCT e.taxon) FILTER (WHERE e.resilience_essence IS NOT NULL)
            AS nb_essences_evaluees,
        ROUND(100.0 * COUNT(DISTINCT e.taxon) FILTER (WHERE e.resilience_essence >= %(seuil)s)
              / NULLIF(COUNT(DISTINCT e.taxon) FILTER (WHERE e.resilience_essence IS NOT NULL), 0), 2)
            AS pct_essences_adaptees_parmi_evaluees
    """
    parametres = {"seuil": SEUIL_RESILIENCE_ADAPTEE}

    # Jointure des arbres et des essences
    jointure = """
        FROM arbres AS a
        LEFT JOIN essence_arboclimat AS e ON a.jointure_espece = e.taxon
    """
    connexion = connexion_bdd()
    curseur = None
    try:
        curseur = connexion.cursor()
        curseur.execute("START TRANSACTION;")

        # Création des vues qui dépendent de nos 2 tables : peut être directement utilisée dans QGIS

        # Bilan par arrondissement
        curseur.execute(
            f"""
            CREATE OR REPLACE VIEW bilan_par_arrondissement AS
            SELECT a.c_ar, {carbone}, {robustesse}
            {jointure}
            GROUP BY a.c_ar;
        """,
            parametres,
        )

        # Bilan par espèce (genre + espece = nom scientifique)
        curseur.execute(f"""
            CREATE OR REPLACE VIEW bilan_par_espece AS
            SELECT a.genre, a.espece, {carbone}
            {jointure}
            GROUP BY a.genre, a.espece;
        """)

        # Bilan par type d'espace
        curseur.execute(
            f"""
            CREATE OR REPLACE VIEW bilan_par_type_espace AS
            SELECT a.domanialite, {carbone}, {robustesse}
            {jointure}
            GROUP BY a.domanialite;
        """,
            parametres,
        )

        # Bilan pour tout Paris
        curseur.execute(
            f"""
            CREATE OR REPLACE VIEW bilan_paris AS
            SELECT {carbone}, {robustesse}
            {jointure};
        """,
            parametres,
        )
        curseur.execute("COMMIT;")
    except Exception:
        print("Erreur lors de l'execution PostgreSQL")
        if curseur is not None:
            curseur.execute("ROLLBACK;")
        raise
    finally:
        if curseur is not None:
            curseur.close()
        connexion.close()

    return True


if __name__ == "__main__":
    creer_vues()
