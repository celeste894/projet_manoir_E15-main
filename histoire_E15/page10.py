def page10(gameState: dict) -> int:
    """Page 10 : Le tunnel étroit qui contourne l'antre du Sphinx."""
    res: int = -2

    print("Vous rampez dans un boyau rocheux très étroit.")
    print("Les pierres coupantes vous égratignent (-1 PV), mais vous débouchez devant une crypte.")
    gameState["vie"] = gameState["vie"] - 1

    if gameState["vie"] <= 0:
        res = -1
    else:
        res = 12

    return res
