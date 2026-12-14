from OUTILS.saisie import demander_choix


def page7(gameState: dict) -> int:
    """Page 7 : La cave humide et l'énigme des trois leviers rouillés."""
    res: int = -2

    print("Une grille en fer bloque le passage. Trois leviers rouillés dépassent du mur.")
    print("1 - Tirer le levier de gauche")
    print("2 - Tirer le levier central")
    print("3 - Tirer le levier de droite")
    choix: str = demander_choix(["1", "2", "3"])

    if choix == "1":
        print("Une fléchette jaillit du mur ! Vous perdez 2 PV, mais la grille s'ouvre.")
        gameState["vie"] = gameState["vie"] - 2
        if gameState["vie"] <= 0:
            res = -1
        else:
            res = 8
    elif choix == "2":
        print("Clic ! Le mécanisme s'enclenche proprement et la grille se soulève.")
        res = 8
    else:
        print("Un nuage de poussière vous fait tousser (-1 PV), puis la grille s'ouvre.")
        gameState["vie"] = gameState["vie"] - 1
        if gameState["vie"] <= 0:
            res = -1
        else:
            res = 8

    return res
