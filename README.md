# Démineur Python

## Présentation
Projet de démineur en Python sur une grille de 10 × 10 cases contenant 5 bombes. Le joueur découvre des cases en indiquant leurs coordonnées. Le but est de découvrir les 95 cases sans bombe.

## Fonctionnalités
- Génération aléatoire de 5 bombes.
- Calcul du nombre de bombes autour de chaque case.
- Affichage des cases découvertes.
- Saisie et vérification des coordonnées.
- Plusieurs tours de jeu.
- Détection de la défaite et de la victoire.
- Affichage de la grille finale.

## Lancement
1. Installer Python 3 si nécessaire.
2. Enregistrer le code dans un fichier, par exemple `demineur.py`.
3. Lancer le programme dans un terminal :

```bash
python demineur.py
```

## Répartition du projet en quatre parties

### Partie 1 — Gabin 

- Initialiser la grille de 100 cases.
- Placer aléatoirement les 5 bombes.
- Comprendre l'utilisation des listes, des boucles `for`, de `random.randint` et des conditions.
- Tester le placement des bombes.

### Partie 2 — Anass 

- Balayer la grille.
- Calculer le nombre de bombes autour de chaque case.
- Vérifier les 8 voisins, en évitant les débordements de lignes et de grille.
- Afficher la grille masquée avec `#`.

### Partie 3 — Abde

- Mémoriser les cases découvertes avec `visible`.
- Demander les coordonnées du joueur.
- Vérifier que les coordonnées sont comprises entre 0 et 9.
- Empêcher de sélectionner une case déjà découverte.
- Afficher les cases découvertes et laisser les autres masquées.

### Partie 4 — Thibaud

- Intégrer et relire les différentes parties.
- Ajouter et vérifier la boucle de jeu `while`.
- Détecter la défaite et la victoire (95 cases découvertes).
- Afficher la grille finale.
- Tester les cas limites, corriger les bugs et coordonner les améliorations.
- Superviser le projet et aider si besoin.

## Règles
- La grille contient 100 cases (10 lignes et 10 colonnes).
- Il y a 5 bombes.
- Les coordonnées des lignes et colonnes vont de 0 à 9.
- Découvrir une bombe met fin à la partie.
- Découvrir les 95 cases sans bombe permet de gagner.

