from ASCII.ascii_prof import ascii_prof
from OUTILS.saisie import demander_choix


def page35(gameState: dict) -> int:
    """Page 35 : Présentation de la Machine de Turing et indices selon l'inventaire."""
    res: int = -2

    print("Devant vous trône une Machine de Turing reliée à la porte de la tour.")
    print("Elle possède une matrice mémoire de 3 lignes par 3 colonnes.")

    if gameState["prof_present"]:
        ascii_prof()
        print("Votre prof d'info ajuste ses lunettes : « Facile ! Activez la case (2, 2) et la case (2, 3) ! »")
    elif "notes de Turing" in gameState["inventaire"]:
        print("Grâce à vos notes : il faut allumer les cases (ligne 2, colonne 2) et (ligne 2, colonne 3).")
    else:
        print("Indice gravé sur le cuivre : « Allumez le cœur (2,2) et son voisin de droite (2,3). »")

    print("\n1 - Programmer la matrice de la machine")
    choix: str = demander_choix(["1"])
    if choix == "1":
        res = 36

    return res
