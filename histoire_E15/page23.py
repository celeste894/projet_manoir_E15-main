from OUTILS.saisie import demander_choix


def page23(gameState: dict) -> int:
    """Page 23 : Effet du muffin bleu — le joueur devient minuscule."""
    res: int = -2

    print("POUF ! La cuisine devient immense autour de vous : vous êtes MINUSCULE !")
    gameState["taille"] = "minuscule"
    print("1 - Vous faufiler dans le conduit d'aération")
    print("2 - Croquer une miette du muffin rouge pour retrouver votre taille normale")
    choix: str = demander_choix(["1", "2"])

    if choix == "1":
        res = 25
    else:
        gameState["taille"] = "normale"
        print("Vous retrouvez votre taille normale.")
        res = 24

    return res
