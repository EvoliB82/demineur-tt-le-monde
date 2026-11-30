import random

# Creation de la grille
grille = [0] * 100

# On place les 5 bombes
for i in range(5):
    bombe = random.randint(0, 99)

    # On cherche une case qui ne contient pas deja de bombe
    while grille[bombe] == -1:
        bombe = random.randint(0, 99)

    # On place la bombe
    grille[bombe] = -1


# On regarde les bombes et on calcule le nombre de bombes autour
for i in range(100):
    if grille[i] != -1:
        compteur = 0

        # Case à gauche
        if i % 10 != 0 and grille[i-1] == -1:
            compteur = compteur + 1

        # Case à droite
        if i % 10 != 9 and grille[i+1] == -1:
            compteur = compteur + 1

        # Case au-dessus
        if i >= 10 and grille[i-10] == -1:
            compteur = compteur + 1

        # Case en dessous
        if i < 90 and grille[i+10] == -1:
            compteur = compteur + 1

        # Case en haut à gauche
        if i >= 10 and i % 10 != 0 and grille[i-11] == -1:
            compteur += 1

        # Case en haut à droite
        if i >= 10 and i % 10 != 9 and grille[i-9] == -1:
            compteur += 1

        # Case en bas à gauche
        if i < 90 and i % 10 != 0 and grille[i+9] == -1:
            compteur += 1

        # Case en bas à droite
        if i < 90 and i % 10 != 9 and grille[i+11] == -1:
            compteur += 1

        # On enregistre le nombre de bombes
        grille[i] = compteur


# On memorise les cases decouvertes
visible = [False] * 100

# On compte le nombre de cases decouvertes sans bombe
decouvertes = 0

# On determine si la partie est terminee
partie_terminee = False


# On affiche la grille
for i in range(100):
    print("#", end=" ")

    if (i + 1) % 10 == 0:
        print()


# On ajoute une boucle pour permettre plusieurs tours
while partie_terminee == False and decouvertes < 95:

    # On demande les coordonnees
    ligne = int(input("Entrez votre ligne entre 0 et 9 : "))
    colonne = int(input("Entrez votre colonne entre 0 et 9 : "))

    # On verifie que les coordonnees sont valides
    while ligne < 0 or ligne > 9 or colonne < 0 or colonne > 9:
        print("Coordonnees invalides !")

        ligne = int(input("Entrez votre ligne entre 0 et 9 : "))
        colonne = int(input("Entrez votre colonne entre 0 et 9 : "))

    # On transforme les coordonnees en position dans la liste
    position = ligne * 10 + colonne

    # On verifie si la case a deja ete decouverte
    while visible[position] == True:
        print("Cette case a deja ete decouverte !")

        ligne = int(input("Entrez votre ligne entre 0 et 9 : "))
        colonne = int(input("Entrez votre colonne entre 0 et 9 : "))

        # On verifie les coordonnees
        while ligne < 0 or ligne > 9 or colonne < 0 or colonne > 9:
            print("Coordonnees invalides !")

            ligne = int(input("Entrez votre ligne entre 0 et 9 : "))
            colonne = int(input("Entrez votre colonne entre 0 et 9 : "))

        position = ligne * 10 + colonne

    # On verifie si le joueur a perdu
    if grille[position] == -1:
        print("BOUM ! Tu as touche une bombe !")
        partie_terminee = True

    else:
        # On decouvre la case
        visible[position] = True
        decouvertes = decouvertes + 1

        print("Bravo ! Pas de bombe !")
        print("Il y a", grille[position], "bombes autour.")

        # On affiche les cases decouvertes
        for i in range(100):

            # Si la case a ete decouverte, on affiche son nombre
            if visible[i] == True:
                print(grille[i], end=" ")

            # Sinon, on affiche un #
            else:
                print("#", end=" ")

            # On passe a la ligne suivante tous les 10 cases
            if (i + 1) % 10 == 0:
                print()


# On verifie si le joueur a gagne
if decouvertes == 95:
    print("FELICITATIONS ! Tu as gagne !")


# On affiche la grille finale
print("Grille finale :")

for i in range(100):

    # On affiche les bombes
    if grille[i] == -1:
        print("X", end=" ")

    # On affiche les nombres
    else:
        print(grille[i], end=" ")

    # On passe a la ligne suivante tous les 10 cases
    if (i + 1) % 10 == 0:
        print()