"""Créé les tables dans la base de donnée avant de mettre les données dedans"""

from connexion_bdd import connexion_bdd


def creer_tables():
    """Crée les tables nécessaires à la base de données."""
    connexion_bdd_en_cours = connexion_bdd()

    # Gestion des erreurs
    try:
        # Permet d'executer les requetes SQL
        curseur = connexion_bdd_en_cours.cursor()

        # Début transaction
        curseur.execute("START TRANSACTION;")

        # Table des essences (création si elle n'existe déjà pas)
        curseur.execute("""
            CREATE TABLE IF NOT EXISTS essence_arboclimat (
                taxon TEXT PRIMARY KEY,
                nom_commun TEXT,
                classification TEXT,
                valeur_moyenne NUMERIC,
                impact_biodiversite NUMERIC,
                impact_qualite_air NUMERIC,
                impact_icu NUMERIC,
                nombre_valeurs INTEGER,
                potentiel_allergisant NUMERIC,
                resilience_essence NUMERIC,
                stockage_carbone NUMERIC,
                classe_hauteur TEXT
            );
        """)

        # Table des arbres
        curseur.execute("""
            CREATE TABLE IF NOT EXISTS arbres (
                id_base BIGINT PRIMARY KEY,
                domanialite TEXT,
                espece TEXT,
                libelle_francais TEXT,
                genre TEXT,
                remarquable TEXT,
                stade_de_developpement TEXT,
                type_emplacement TEXT,
                variete_ou_cultivar TEXT,
                adresse TEXT,
                arrondissement TEXT,
                c_ar INTEGER CHECK (c_ar BETWEEN 1 AND 20),
                circonference_en_cm NUMERIC,
                hauteur_en_m NUMERIC,
                geopoint_2d TEXT,
                latitude NUMERIC,
                longitude NUMERIC,
                jointure_espece TEXT,

                FOREIGN KEY (jointure_espece) REFERENCES essence_arboclimat (taxon)
            );
        """)

        curseur.execute("COMMIT;")

    except Exception:
        # Si on a une erreur, on rollback (on revient avant la transaction)
        print("Erreur lors de l'execution PostgreSQL")
        if curseur is not None:
            curseur.execute("ROLLBACK;")
    finally:
        # Dans tous les cas, on ferme le curseur et la connexion
        if curseur is not None:
            curseur.close()
        connexion_bdd_en_cours.close()
