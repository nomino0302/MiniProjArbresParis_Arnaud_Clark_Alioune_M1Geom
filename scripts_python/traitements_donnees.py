"""Fichier regroupant tous les traitements de données"""

import pandas as pd
import geopandas as gpd
import os


# Renvoie un chemin qui fonctionne avec tous les OS et qui marche peu importe d'où on l'execute
dossier = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "donnees_propres"
)


def inventaire_arbres():
    """Renvoie les arbres situés dans les limites de Paris."""
    # Lecture des arbres (CSV)
    arbres = pd.read_csv(
        os.path.join(dossier, "arbres_paris_clean.csv"), sep=";", encoding="mac_roman"
    )

    # Séparation des coordonnées en longitude latitude (1 champ CSV --> 2 colonnes python)
    coordonnees = arbres["geo_point_2d"].str.split(",", n=1, expand=True)
    arbres["latitude"] = pd.to_numeric(coordonnees[0].str.strip(), errors="coerce")
    arbres["longitude"] = pd.to_numeric(coordonnees[1].str.strip(), errors="coerce")

    # On enleve les arbres sans coordonnées
    arbres_valides = arbres.dropna(subset=["latitude", "longitude"]).copy()

    # Création des points géographiques
    points = gpd.GeoDataFrame(
        arbres_valides,
        geometry=gpd.points_from_xy(
            arbres_valides["longitude"], arbres_valides["latitude"]
        ),
        crs="EPSG:4326",
    )

    # Lecture de la géographie de Paris (arrondissements) (obtenu via https://opendata.paris.fr/explore/assets/arrondissements/)
    limites = gpd.read_file(os.path.join(dossier, "arrondissements.geojson"))
    limites = limites.to_crs(points.crs)

    # Arbres dans Paris intra-muros + leurs arrondissement
    dans_paris = gpd.sjoin(
        points, limites[["c_ar", "geometry"]], how="inner", predicate="intersects"
    )

    # Cas arbres sur des limites d'arrondissements
    dans_paris = dans_paris.sort_values("c_ar")
    dans_paris = dans_paris.drop_duplicates(subset="id_base")

    # On retrouve un DataFrame pandas classique pour l'import en base
    arbres_paris = pd.DataFrame(dans_paris.drop(columns=["geometry", "index_right"]))
    return arbres_paris.rename(columns={"geo_point_2d": "geopoint_2d"})


def essences_arbres():
    """Renvoie les essences avec les noms de colonnes de la base."""
    essences = pd.read_csv(
        os.path.join(dossier, "arboclimat_essence_clean.csv"),
        sep=";",
        encoding="mac_roman",
        decimal=",",
    )

    return essences.rename(
        columns={
            "num_commun": "nom_commun",
            "valeur_moy": "valeur_moyenne",
            "Classification": "classification",
            "impact_sur_biodiversite": "impact_biodiversite",
            "impact_sur_qualite_air": "impact_qualite_air",
            "impact_sur_icu": "impact_icu",
            "nbre_valeurs": "nombre_valeurs",
            "potentiel_allergissant": "potentiel_allergisant",
            "resilience_de_l_essence": "resilience_essence",
            "Hauteur": "classe_hauteur",
        }
    )
