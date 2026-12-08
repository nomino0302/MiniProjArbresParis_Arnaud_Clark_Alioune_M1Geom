"""Fichier permettant de récupérer la connexion avec la base de données SQL"""

import os
import psycopg2
from dotenv import load_dotenv

# On charge les données du .env dans l'environnement de l'OS
# Renvoie un chemin qui fonctionne avec tous les OS, peu importe d'où on l'exécute
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))


def connexion_bdd() -> psycopg2.extensions.connection:
    """Ouvre et renvoie une connexion à la base de données."""
    # Connexion base de données Postgres (objet a récupérer)
    # psycopg2.extensions.connection pour dire a nos autres fichiers que l'objet connexion est une connexion psycopg2 (pour l'autocomplétion)
    connexion_bdd_en_cours: psycopg2.extensions.connection = psycopg2.connect(
        host=os.environ["POSTGRES_HOST"],
        port=int(os.environ["POSTGRES_PORT"]),
        dbname=os.environ["POSTGRES_NAME"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )
    return connexion_bdd_en_cours
