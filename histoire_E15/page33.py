def page33(gameState: dict) -> int:
    """Page 33 : Fouille du rayon Bestiaire — bonus d'attaque et de soin."""
    res: int = -2

    print("Vous consultez un grimoire sur les dragons et trouvez une herbe médicinale (+2 PV).")
    print("Vous apprenez aussi le point faible des dragons (+2 Force) !")
    gameState["force"] = gameState["force"] + 2
    gameState["vie"] = gameState["vie"] + 2
    if gameState["vie"] > gameState["vie_max"]:
        gameState["vie"] = gameState["vie_max"]

    res = 34
    return res
