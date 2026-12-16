"""Fichier d'ajout des données corrigés dans nos tables Postgres"""

import pandas as pandas
from psycopg2 import sql
from psycopg2.extras import execute_values
from connexion_bdd import connexion_bdd
from traitements_donnees import essences_arbres, inventaire_arbres


# Colonnes des deux tables, dans l'ordre souhaité pour l'import
COLONNES_ESSENCES = [
    "taxon",
    "nom_commun",
    "classification",
    "valeur_moyenne",
    "impact_biodiversite",
    "impact_qualite_air",
    "impact_icu",
    "nombre_valeurs",
    "potentiel_allergisant",
    "resilience_essence",
    "stockage_carbone",
    "classe_hauteur",
]

COLONNES_ARBRES = [
    "id_base",
    "domanialite",
    "espece",
    "libelle_francais",
    "genre",
    "remarquable",
    "stade_de_developpement",
    "type_emplacement",
    "variete_ou_cultivar",
    "adresse",
    "arrondissement",
    "c_ar",
    "circonference_en_cm",
    "hauteur_en_m",
    "geopoint_2d",
    "latitude",
    "longitude",
    "jointure_espece",
]


def ajouter_donnees(nom_table, colonnes, dataframe):
    """Ajoute les colonnes d'un DataFrame dans la table indiquée"""
    # Remplace les valeurs manquantes de pandas par NULL dans PostgreSQL
    donnees = dataframe[colonnes].astype(
        object
    )  # Permet aux données de contenir des objets Python tels que None
    donnees = donnees.where(pandas.notna(donnees), None)  # Donnée manquante = None
    lignes = donnees.itertuples(
        index=False, name=None
    )  # Itérateur : permet de boucler sur cette variable

    connexion_bdd_en_cours = connexion_bdd()
    curseur = None

    try:
        curseur = connexion_bdd_en_cours.cursor()
        curseur.execute("START TRANSACTION;")

        # Identifie les noms de table et de colonnes dans la requête
        # sql.SQL et sql.Identifier pour éviter les problèmes de caractères type " et ' notamment
        requete = sql.SQL("INSERT INTO {} ({}) VALUES %s").format(
            sql.Identifier(nom_table),
            sql.SQL(", ").join(
                sql.Identifier(colonne) for colonne in colonnes
            ),  # Compréhension de liste
        )

        # Insère les lignes par lots de 1000 pour éviter le lag
        # execute_values remplace le %s
        execute_values(curseur, requete, lignes, page_size=1000)
        curseur.execute("COMMIT;")

    except Exception:
        # Annule l'import de cette table en cas d'erreur
        print("Erreur lors de l'execution PostgreSQL")
        if curseur is not None:
            curseur.execute("ROLLBACK;")
    finally:
        if curseur is not None:
            curseur.close()
        connexion_bdd_en_cours.close()


def ajouter_essences():
    """Ajoute les essences dans la base"""
    essences = essences_arbres()
    ajouter_donnees("essence_arboclimat", COLONNES_ESSENCES, essences)


def ajouter_arbres():
    """Ajoute les arbres de Paris dans la base"""
    arbres = inventaire_arbres()
    essences = essences_arbres()  # Pour la jointure

    # On récupère les taxons connus dans le CSV des essences (sans doublons)
    taxons = set(essences["taxon"].dropna())

    # Pour chaque arbre, vérifie si sa valeur correspond à un taxon connu
    correspondance = arbres["jointure_espece"].isin(taxons)

    # Pas de correspondance pour la jointure ? jointure_espece = NULL
    sans_correspondance = correspondance == False
    # Modification [ligne, colonne]
    arbres.loc[sans_correspondance, "jointure_espece"] = None

    ajouter_donnees("arbres", COLONNES_ARBRES, arbres)
