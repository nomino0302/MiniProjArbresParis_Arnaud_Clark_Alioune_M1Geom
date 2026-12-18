# Mini-projet - Analyse climatique des arbres de Paris

## 1. Présentation

- Codes sources : `scripts_python/` et `analyse statistique/analyse statistique.R`
- Données produites : `donnees_propres/` et `livrables/`
- Slides : `livrables/DiapoMiniProjetM1Geom_Arnaud_Alioune_Clark.pdf`
- Rapport : `livrables/synthèse info .pdf`
- Projet QGIS : `qgis/Projet QGIS/arbresparis.qgz`

## 2. Prérequis

Les outils suivants doivent être installés avant de commencer le projet :

- Python 3
- pip
- PostgreSQL
- QGIS
- Git

Visual Studio Code (VS Code) est recommandé comme environnement de développement.

## 3. Git / GitHub

### 3.1. Cloner le projet

Lors de la première utilisation, cloner le dépôt GitHub sur sa machine :

```bash
git clone https://github.com/nomino0302/MiniProjArbresParis_Arnaud_Clark_Alioune_M1Geom.git
cd MiniProjArbresParis_Arnaud_Clark_Alioune_M1Geom
```

**Équivalent VS Code :** ouvrir la palette de commandes (`Ctrl+Shift+P` ou `Cmd+Shift+P` sur macOS), sélectionner `Git: Clone` et renseigner l'URL du dépôt.

### 3.2. Créer une branche

Chaque développeur doit travailler sur sa propre branche afin de ne pas modifier directement la branche principale `main`.

Depuis GitHub :

1. Sélectionner la branche `main`.
2. Ouvrir le menu de sélection des branches.
3. Créer une nouvelle branche en respectant la nomenclature suivante :

```text
{nom}/{objet_branche}
```

Exemples :

- `arnaud/import_postgresql`
- `alioune/nettoyage_fme`
- `clark/cartographie_qgis`

### 3.3. Récupérer la branche en local

Récupérer les dernières modifications du dépôt distant :

```bash
git pull
```

Se déplacer sur la branche créée précédemment :

```bash
git switch {nom_branche}
```

Exemple :

```bash
git switch arnaud/import_postgresql
```

Si la branche n'est pas reconnue, exécuter :

```bash
git fetch origin
```

Puis relancer la commande `git switch`.

**Équivalent VS Code :**

- Ouvrir l'onglet « Contrôle de code source ».
- Cliquer sur les trois points, puis sur « Pull ».
- Si nécessaire, effectuer un « Fetch ».
- Cliquer sur le nom de la branche en bas à gauche de VS Code.
- Sélectionner la branche souhaitée.

### 3.4. Effectuer et enregistrer les modifications

Effectuer les modifications nécessaires dans les fichiers du projet.

Vérifier l'état des fichiers :

```bash
git status
```

Ajouter toutes les modifications à la zone de préparation (staging) :

```bash
git add .
```

Il est également possible d'ajouter un fichier en particulier :

```bash
git add chemin/du/fichier
```

Créer un commit pour enregistrer les modifications dans l'historique Git :

```bash
git commit -m "Description des modifications"
```

Envoyer les commits vers GitHub :

```bash
git push
```

Si aucun lien avec la branche distante n'est encore configuré :

```bash
git push -u origin {nom_branche}
```

Il est recommandé de réaliser régulièrement des commits avec des messages courts et explicites.

**Équivalent VS Code :**

- Ouvrir l'onglet « Contrôle de code source ».
- Consulter les fichiers modifiés.
- Cliquer sur le bouton `+` à côté d'un fichier pour l'ajouter au staging.
- Cliquer sur le bouton `+` à côté de « Changes » pour ajouter tous les fichiers.
- Renseigner un message de commit.
- Cliquer sur « Commit ».
- Cliquer sur « Push » ou « Publish Branch » si la branche n'est pas encore publiée.

### 3.5. Créer une Pull Request

Une fois les modifications terminées et envoyées sur GitHub :

1. Se rendre sur le dépôt GitHub.
2. Sélectionner la branche sur laquelle le travail a été réalisé.
3. Cliquer sur « Compare & pull request » ou créer une nouvelle Pull Request depuis l'onglet « Pull requests ».
4. Vérifier que la branche de destination (`base`) est `main` et que la branche source (`compare`) est la branche de travail.
5. Renseigner un titre et une description des modifications.
6. Cliquer sur « Create pull request ».

Une Pull Request permet de proposer les modifications d'une branche afin de les vérifier avant leur intégration dans la branche principale.

Cette opération peut également être réalisée depuis VS Code avec l'extension « GitHub Pull Requests ».

### 3.6. Résoudre les conflits

Un conflit peut apparaître lorsque plusieurs développeurs modifient une même partie d'un fichier et que Git ne peut pas fusionner automatiquement leurs modifications.

Les conflits doivent être résolus avant de finaliser le merge.

Ils peuvent être résolus directement depuis GitHub lorsque cela est possible, ou depuis le dépôt local.

Pour intégrer les dernières modifications de `main` dans sa branche de travail :

```bash
git fetch origin
git merge origin/main
```

Corriger manuellement les fichiers en conflit, puis enregistrer les corrections :

```bash
git add .
git commit -m "Résolution des conflits"
git push
```

**Équivalent VS Code :**

- Effectuer un « Fetch » depuis le contrôle de code source.
- Ouvrir la palette de commandes.
- Sélectionner `Git: Merge Branch` puis `origin/main`.
- Ouvrir les fichiers en conflit.
- Utiliser l'éditeur de fusion ou les options suivantes :
  - `Accept Current Change` : conserver la modification locale.
  - `Accept Incoming Change` : conserver la modification entrante.
  - `Accept Both Changes` : conserver les deux modifications.
- Vérifier le résultat final.
- Ajouter les fichiers au staging, effectuer un commit et un push.

### 3.7. Fusionner la branche (Merge)

Une fois la Pull Request vérifiée et les éventuels conflits résolus :

1. Ouvrir la Pull Request sur GitHub.
2. Vérifier les modifications.
3. Cliquer sur « Merge pull request ».
4. Cliquer sur « Confirm merge ».

Les modifications sont désormais intégrées dans la branche `main`.

La branche de travail peut ensuite être supprimée si elle n'est plus utilisée.

### 3.8. Mettre à jour le dépôt local

Après la fusion, revenir sur la branche principale et récupérer sa dernière version :

```bash
git switch main
git pull
```

**Équivalent VS Code :**

- Cliquer sur le nom de la branche en bas à gauche.
- Sélectionner `main`.
- Ouvrir le contrôle de code source.
- Cliquer sur les trois points, puis sur « Pull ».

### 3.9. Récapitulatif des commandes Git

| Commande | Description |
|---|---|
| `git clone` | Cloner un dépôt distant |
| `git status` | Consulter l'état des modifications |
| `git branch` | Lister les branches locales |
| `git fetch` | Récupérer les informations du dépôt distant sans les intégrer |
| `git pull` | Récupérer et intégrer les modifications distantes |
| `git switch` | Changer de branche |
| `git add` | Préparer les modifications pour un commit |
| `git commit` | Enregistrer les modifications dans l'historique local |
| `git push` | Envoyer les commits vers le dépôt distant |
| `git merge` | Fusionner deux branches |
| `git log` | Consulter l'historique des commits |

## 4. Mettre en place l'environnement Python

### 4.1. Se déplacer dans le dossier du projet Python

Avant d'exécuter les commandes suivantes, se déplacer dans le dossier contenant le projet Python et son fichier `requirements.txt`.

```bash
cd scripts_python
```

### 4.2. Créer un environnement virtuel

Un environnement virtuel permet d'isoler les dépendances Python d'un projet afin de ne pas modifier l'environnement Python global de la machine.

**Windows :**

```powershell
python -m venv .venv
```

**macOS / Linux :**

```bash
python3 -m venv .venv
```

### 4.3. Activer l'environnement virtuel

**Windows (PowerShell) :**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD) :**

```cmd
.venv\Scripts\activate.bat
```

**macOS / Linux :**

```bash
source .venv/bin/activate
```

Une fois l'environnement activé, le préfixe `(.venv)` devrait apparaître dans le terminal.

Dans VS Code, sélectionner également l'interpréteur Python de l'environnement virtuel depuis la palette de commandes avec `Python: Select Interpreter`.

### 4.4. Installer les dépendances

Mettre à jour pip :

```bash
python -m pip install --upgrade pip
```

Installer les bibliothèques nécessaires au projet :

```bash
python -m pip install -r requirements.txt
```

Le fichier `requirements.txt` contient les dépendances nécessaires au fonctionnement du projet Python.

### 4.5. Configurer les variables d'environnement

Créer une copie du fichier `.env.example` en la nommant `.env`.

**Windows (PowerShell) :**

```powershell
Copy-Item .env.example .env
```

**Windows (CMD) :**

```cmd
copy .env.example .env
```

**macOS / Linux :**

```bash
cp .env.example .env
```

Ouvrir le fichier `.env` et renseigner les variables nécessaires au fonctionnement du projet.

Le fichier `.env.example` sert de modèle de configuration partagé entre les développeurs.

Le fichier `.env` contient les valeurs propres à chaque utilisateur, notamment les éventuels identifiants et mots de passe.

### 4.6. Ajouter une nouvelle dépendance

Pour installer une nouvelle bibliothèque :

```bash
python -m pip install nom_bibliotheque
```

Mettre ensuite à jour le fichier `requirements.txt` :

```bash
python -m pip freeze > requirements.txt
```

Les modifications du fichier `requirements.txt` doivent être envoyées sur GitHub afin que les autres développeurs puissent installer les nouvelles dépendances.

### 4.7. Exécuter les tests

Si le projet utilise Pytest :

```bash
python -m pytest -v tests/tests_SQL_bdd.py
```

### 4.8. Désactiver l'environnement virtuel

```bash
deactivate
```

## Crédits

- Arnaud MIRALLES
- Alioune GUEYE
- Clark DATURA
