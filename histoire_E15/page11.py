def page11(gameState: dict) -> int:
    """Page 11 : Bénédiction du Sphinx après la résolution de son énigme."""
    res: int = -2

    print("Impressionné par votre intelligence, le Sphinx restaure 2 de vos PV !")
    gameState["vie"] = gameState["vie"] + 2
    if gameState["vie"] > gameState["vie_max"]:
        gameState["vie"] = gameState["vie_max"]
    print(f"Vos PV sont maintenant de {gameState['vie']}/{gameState['vie_max']}.")

    res = 12
    return res
