from OUTILS.saisie import demander_choix


def page37(gameState: dict) -> int:
    """Page 37 : Antichambre de la tour et possibilité d'utiliser la trousse de soin."""
    res: int = -2

    print("Vous arrivez au sommet de la tour. Une chaleur intense émane de la salle voisine.")
    if "trousse de soin" in gameState["inventaire"]:
        print("Vous utilisez les bandages de votre trousse de soin avant l'affrontement (+3 PV) !")
        gameState["vie"] = gameState["vie"] + 3
        if gameState["vie"] > gameState["vie_max"]:
            gameState["vie"] = gameState["vie_max"]

    print("1 - Franchir l'arche et affronter le gardien de la tour")
    choix: str = demander_choix(["1"])
    if choix == "1":
        res = 38

    return res
