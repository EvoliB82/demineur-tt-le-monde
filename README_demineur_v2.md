# Démineur Python

## Présentation
Ce projet est un démineur en Python jouable dans un terminal. Le jeu utilise une grille de 10 × 10 cases contenant 5 bombes. Le joueur doit découvrir les 95 cases sans bombe pour gagner.

## Fonctionnalités
- Génération aléatoire de 5 bombes sans doublon.
- Calcul du nombre de bombes autour de chaque case (8 voisines).
- Affichage de la grille avec les numéros de lignes et de colonnes.
- Découverte de cases à partir de coordonnées saisies par le joueur.
- Vérification des coordonnées et gestion des saisies non numériques.
- Placement et retrait de drapeaux.
- Refus de découvrir une case déjà découverte ou marquée d'un drapeau.
- Découverte automatique des cases voisines lorsqu'une case contient 0.
- Détection de la victoire et de la défaite.
- Affichage de la grille complète à la fin de la partie.

## Prérequis
- Python 3.
- Aucun module externe à installer : le programme utilise uniquement `random`, qui fait partie de la bibliothèque standard de Python.

## Installation et lancement
1. Télécharger ou cloner le dépôt.
2. Enregistrer le programme dans un fichier, par exemple `demineur.py`.
3. Ouvrir un terminal dans le dossier du projet.
4. Exécuter :

```bash
python demineur.py
```

Selon l'installation de Python, la commande peut aussi être :

```bash
python3 demineur.py
```

## Comment jouer
- Saisir `d` pour découvrir une case.
- Saisir `f` pour placer ou retirer un drapeau.
- Entrer une ligne puis une colonne, chacune comprise entre `0` et `9`.
- `#` représente une case cachée.
- `F` représente un drapeau.
- Un nombre indique le nombre de bombes parmi les huit cases voisines.
- `X` représente une bombe dans la grille finale.

La partie se termine lorsque le joueur découvre une bombe ou découvre les 95 cases sans bombe.

## Organisation du travail — quatre parties

### Partie 1 - Gabin

- Initialiser la grille de 100 cases.
- Placer aléatoirement les 5 bombes sans en placer deux sur la même case.
- Utiliser les listes, les boucles `for` et `while`, les conditions et `random.randint`.
- Vérifier que la grille contient bien 5 bombes.

### Partie 2 - Anass

- Parcourir les 100 cases de la grille.
- Calculer le nombre de bombes autour de chaque case.
- Vérifier les 8 voisines en évitant les débordements de ligne et de grille.
- Créer et utiliser l'affichage de la grille, avec les indices des lignes et des colonnes.

### Partie 3 — Abde 

- Écrire `demander_nombre(message)` pour contrôler les coordonnées et gérer les saisies non numériques avec `try` / `except`.
- Mémoriser les cases découvertes dans `visible`.
- Mémoriser les drapeaux dans `drapeau`.
- Gérer les actions découvrir (`d`) et drapeau (`f`).
- Empêcher la découverte d'une case déjà découverte ou portant un drapeau.
- Révéler automatiquement les cases voisines des cases contenant 0.

### Partie 4 — Thibaud 

- Relire et intégrer les différentes parties.
- Superviser la boucle principale de jeu et les transitions entre les actions.
- Vérifier la détection de la victoire (95 cases découvertes) et de la défaite (bombe découverte).
- Vérifier l'affichage de la grille finale.
- Tester les cas limites : coordonnées invalides, cases déjà découvertes, drapeaux, coins et bords de la grille.
- Coordonner les corrections et s'assurer que le programme complet fonctionne.
- Superviser le projet et aider au besoin

## Règles du jeu
- La grille comporte 10 lignes et 10 colonnes, indexées de 0 à 9.
- Elle contient 5 bombes.
- Le joueur gagne en découvrant les 95 cases sans bombe.
- Découvrir une bombe met fin à la partie.
- Un drapeau sert à marquer une case suspectée de contenir une bombe ; il ne garantit pas que cette case est une bombe.

## Améliorations possibles
- Ajouter un compteur de drapeaux et de bombes restantes.
- Ajouter un chronomètre et un nombre de coups.
- Permettre de recommencer une partie sans relancer le programme.
- Ajouter plusieurs niveaux de difficulté.
- Créer une interface graphique ou une version web.
