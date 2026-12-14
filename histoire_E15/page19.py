from ASCII.ascii_vampire import ascii_vampire


def page19(gameState: dict) -> int:
    """Page 19 : Trahison de Draculora si le joueur lui fait confiance."""
    res: int = -2

    ascii_vampire()
    print("« HAHAHA ! Je vous ai bien eu ! Mon vrai nom est Draculora ! »")
    print("Elle vous mord avant de disparaître en fumée ! Vous perdez 3 PV.")
    gameState["vie"] = gameState["vie"] - 3

    if gameState["vie"] <= 0:
        res = -1
    else:
        print("Secoué, vous poussez la porte battante menant aux cuisines.")
        res = 21

    return res
