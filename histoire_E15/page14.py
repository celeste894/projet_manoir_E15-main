def page14(gameState: dict) -> int:
    """Page 14 : Fuite risquée sous la herse de la crypte."""
    res: int = -2

    print("Vous sprintez à toute vitesse ! La créature vous griffe l'épaule (-3 PV),")
    print("mais vous parvenez à glisser sous la herse jusqu'à la salle suivante.")
    gameState["vie"] = gameState["vie"] - 3

    if gameState["vie"] <= 0:
        res = -1
    else:
        res = 15

    return res
