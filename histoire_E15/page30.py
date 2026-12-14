from ASCII.ascii_fantome import ascii_fantome
from OUTILS.saisie import demander_choix


def page30(gameState: dict) -> int:
    """Page 30 : Épreuve de logique booléenne avec le fantôme bibliothécaire."""
    res: int = -2

    ascii_fantome()
    print("Un fantôme à lunettes flotte devant la bibliothèque :")
    print("« Halte ! Si A est Vrai et B est Faux, que vaut (A and not B) ? »")
    print("1 - Vrai (True)")
    print("2 - Faux (False)")
    choix: str = demander_choix(["1", "2"])

    if choix == "1":
        print("« Exact ! » sourit le fantôme en vous ouvrant les portes.")
        res = 31
    else:
        print("« Faux ! » La marche sous vos pieds s'effondre (-2 PV) !")
        gameState["vie"] = gameState["vie"] - 2
        if gameState["vie"] <= 0:
            res = -1
        else:
            res = 31

    return res
