import random


# On demande un nombre entre 0 et 9 jusqu'a ce qu'il soit valide
def demander_nombre(message):
    while True:
        try:
            nombre = int(input(message))

            if 0 <= nombre <= 9:
                return nombre

        # Si le joueur n'a pas tape un nombre
        except ValueError:
            pass

        print("Coordonnees invalides !")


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

# On memorise les cases avec un drapeau
drapeau = [False] * 100

# On compte le nombre de cases decouvertes sans bombe
decouvertes = 0

# On determine si la partie est terminee
partie_terminee = False


# On affiche la grille (finale vaut True a la fin de la partie)
def afficher_grille(finale):

    # On affiche les numeros des colonnes
    print("    0 1 2 3 4 5 6 7 8 9")
    print("   --------------------")

    for i in range(100):

        # On affiche le numero de la ligne au debut de chaque ligne
        if i % 10 == 0:
            print(i // 10, "|", end=" ")

        # A la fin, on affiche les bombes
        if finale and grille[i] == -1:
            print("X", end=" ")

        # Si la case est decouverte ou si la partie est finie, on affiche son nombre
        elif finale or visible[i]:
            print(grille[i], end=" ")

        # Si la case a un drapeau, on affiche un F
        elif drapeau[i]:
            print("F", end=" ")

        # Sinon, on affiche un #
        else:
            print("#", end=" ")

        # On passe a la ligne suivante tous les 10 cases
        if (i + 1) % 10 == 0:
            print()


# On affiche la grille
afficher_grille(False)


# On ajoute une boucle pour permettre plusieurs tours
while partie_terminee == False and decouvertes < 95:

    # On demande l'action du joueur
    action = input("Tapez d pour decouvrir ou f pour mettre/enlever un drapeau : ")

    while action != "d" and action != "f":
        print("Action invalide !")
        action = input("Tapez d pour decouvrir ou f pour mettre/enlever un drapeau : ")

    # On demande les coordonnees
    ligne = demander_nombre("Entrez votre ligne entre 0 et 9 : ")
    colonne = demander_nombre("Entrez votre colonne entre 0 et 9 : ")

    # On transforme les coordonnees en position dans la liste
    position = ligne * 10 + colonne

    # On verifie si la case a deja ete decouverte
    if visible[position]:
        print("Cette case a deja ete decouverte !")

    # On met ou on enleve un drapeau
    elif action == "f":
        drapeau[position] = not drapeau[position]
        afficher_grille(False)

    # On empeche de decouvrir une case avec un drapeau
    elif drapeau[position]:
        print("Il y a un drapeau ! Enlevez-le d'abord.")

    # On verifie si le joueur a perdu
    elif grille[position] == -1:
        print("BOUM ! Tu as touche une bombe !")
        partie_terminee = True

    else:
        print("Bravo ! Pas de bombe !")
        print("Il y a", grille[position], "bombes autour.")

        # On met la case dans la liste des cases a decouvrir
        a_decouvrir = [position]

        while len(a_decouvrir) > 0:
            case = a_decouvrir.pop()

            # On ignore les cases deja decouvertes ou avec un drapeau
            if visible[case] or drapeau[case]:
                continue

            # On decouvre la case
            visible[case] = True
            decouvertes = decouvertes + 1

            # Si la case vaut 0, on ajoute toutes ses voisines
            if grille[case] == 0:
                l = case // 10
                c = case % 10

                # max et min evitent de sortir de la grille
                for voisin_l in range(max(0, l - 1), min(10, l + 2)):
                    for voisin_c in range(max(0, c - 1), min(10, c + 2)):
                        a_decouvrir.append(voisin_l * 10 + voisin_c)

        # On affiche les cases decouvertes
        afficher_grille(False)


# On verifie si le joueur a gagne
if decouvertes == 95:
    print("FELICITATIONS ! Tu as gagne !")


# On affiche la grille finale
print("Grille finale :")
afficher_grille(True)
