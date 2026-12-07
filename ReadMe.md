 # Apprendre Git

Git est un outil de gestion de versions qui permet de suivre les changements d’un projet.

## Démarrer

```bash
git init                     # créer un dépôt Git
git status                   # voir l’état des fichiers
git add nom-du-fichier       # préparer un fichier
git add .                    # préparer tous les changements
git commit -m "Mon message"  # enregistrer les changements
```

## Consulter l’historique

```bash
git log --oneline            # afficher les commits
git diff                     # voir les changements non préparés
```

## Travailler avec une branche

```bash
git branch                   # lister les branches
git switch -c ma-branche     # créer et rejoindre une branche
git switch main              # revenir sur main
git merge ma-branche         # fusionner une branche dans la branche actuelle
```

## Envoyer le projet vers un dépôt distant

```bash
git remote add origin URL    # associer un dépôt distant
git push -u origin main      # envoyer la branche main
git pull                     # récupérer les changements
```

Un cycle courant : modifier des fichiers, vérifier avec `git status`, préparer avec `git add`, puis enregistrer avec `git commit`.
