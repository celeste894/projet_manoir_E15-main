def page11(gameState: dict) -> int:
    """Page 11 : Bénédiction du Sphinx après la résolution de son énigme."""
    res: int = -2

    print("Impressionné par votre intelligence, le Sphinx restaure 2 de vos PV !")
    gameState["vie"] = gameState["vie"] + 2
    print(f"Vos PV sont maintenant de {gameState['vie']}.")

    res = 12
    return res
