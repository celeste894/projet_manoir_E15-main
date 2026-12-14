"""
Fonctions annexes pour les énigmes, l'affichage de statut et la manipulation
de listes et de listes de listes (plan du manoir et ruban de Turing).
"""


def afficher_statut(gameState: dict) -> None:
    """
    Affiche un résumé clair des caractéristiques et de l'inventaire du joueur.

    Paramètre :
        gameState (dict) : dictionnaire principal contenant l'état de la partie.
    """
    print("-" * 55)
    print(f"Joueur : {gameState['nom']} | PV : {gameState['vie']}/{gameState['vie_max']} | "
          f"Force : {gameState['force']} | Taille : {gameState['taille']}")
    print(f"Inventaire : {gameState['inventaire']}")
    print(f"Code découvert : [{gameState['indices']['chiffre_1']} - "
          f"{gameState['indices']['chiffre_2']} - {gameState['indices']['chiffre_3']}]")
    print("-" * 55)


def afficher_grille(grille: list) -> None:
    """
    Affiche une grille représentée par une liste de listes (2D) ligne par ligne.

    Paramètre :
        grille (list) : liste de listes contenant les cases à afficher.
    """
    print("+" + "-" * 47 + "+")
    # Parcours de chaque ligne de la liste de listes
    for ligne in grille:
        texte_ligne: str = "| "
        for case in ligne:
            texte_ligne = texte_ligne + f"{str(case):<13} | "
        print(texte_ligne)
        print("+" + "-" * 47 + "+")


def fouiller_liste(elements: list, cible: str) -> bool:
    """
    Parcourt une liste d'éléments avec une boucle for pour vérifier
    si l'élément recherché s'y trouve et affiche l'inspection.

    Paramètres :
        elements (list) : liste des éléments inspectés.
        cible (str)     : nom de l'objet recherché.
    Retour :
        res (bool) : True si l'objet cible a été trouvé, False sinon.
    """
    res: bool = False
    for objet in elements:
        print(f"  - Vous inspectez : {objet}...")
        if objet == cible:
            res = True
    return res


def poser_enigme_chiffre(question: str, reponse_attendue: str, max_essais: int) -> bool:
    """
    Pose une énigme ou demande un code avec un nombre limité de tentatives.

    Paramètres :
        question (str)         : énoncé affiché au joueur.
        reponse_attendue (str) : chaîne exacte attendue pour réussir.
        max_essais (int)       : nombre maximal d'essais autorisés.
    Retour :
        res (bool) : True si le joueur trouve la réponse, False après épuisement des essais.
    """
    res: bool = False
    essais: int = 0

    print(question)
    # La boucle s'arrête dès que la réponse est trouvée OU que max_essais est atteint
    while essais < max_essais and not res:
        tentative: str = input(f"Essai {essais + 1}/{max_essais} > ").strip()
        if tentative == reponse_attendue:
            res = True
        else:
            essais = essais + 1
            if essais < max_essais:
                print(f"Mauvaise réponse ! Il vous reste {max_essais - essais} essai(s).")

    return res


def activer_case_grille(grille: list, indice_ligne: int, indice_colonne: int) -> None:
    """
    Modifie une case précise dans une liste de listes (ruban 3x3 de Turing)
    en faisant basculer sa valeur entre 0 et 1.

    Paramètres :
        grille (list)        : matrice 3x3 d'entiers (0 ou 1).
        indice_ligne (int)   : index de la ligne (0, 1 ou 2).
        indice_colonne (int) : index de la colonne (0, 1 ou 2).
    """
    if grille[indice_ligne][indice_colonne] == 0:
        grille[indice_ligne][indice_colonne] = 1
    else:
        grille[indice_ligne][indice_colonne] = 0


def verifier_grille_turing(grille: list) -> bool:
    """
    Vérifie si la configuration de la liste de listes correspond au motif cible :
    la case centrale (1, 1) et la case milieu-droite (1, 2) doivent valoir 1.

    Paramètre :
        grille (list) : matrice 3x3 représentant la mémoire de la machine.
    Retour :
        res (bool) : True si la configuration est valide, False sinon.
    """
    res: bool = False
    total_actifs: int = 0

    # Comptage du nombre total de cases actives (égales à 1) dans la matrice
    for ligne in grille:
        for valeur in ligne:
            if valeur == 1:
                total_actifs = total_actifs + 1

    # Condition de réussite : exactement 2 cases actives aux positions (1,1) et (1,2)
    if total_actifs == 2 and grille[1][1] == 1 and grille[1][2] == 1:
        res = True

    return res
