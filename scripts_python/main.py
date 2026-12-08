"""Fichier principal d'exécution : création BDD, traitements, remplissage, ..."""

from creation_bdd import creer_tables
from ajout_donnees_bdd import ajouter_essences, ajouter_arbres


def main():
    print("Création des tables Postgres...")
    creer_tables()
    print("Création des tables terminée")

    print("Import des essences en cours...")
    ajouter_essences()
    print("Import des essences terminé")

    print("Préparation et import des arbres de Paris...")
    ajouter_arbres()
    print("Import des arbres terminé")

    print("Fini !")


if __name__ == "__main__":
    main()
