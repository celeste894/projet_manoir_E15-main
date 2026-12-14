from ASCII.ascii_vampire import ascii_vampire
from OUTILS.combat import combat_vampire


def page26(gameState: dict) -> int:
    """Page 26 : Le cellier gardé par un vampire mineur."""
    res: int = -2

    ascii_vampire()
    print("Un vampire surgissant derrière les tonneaux vous barre la route !")

    if "ail" in gameState["inventaire"]:
        print("Vous brandissez votre gousse d'ail ! Le vampire recule et s'enfuit aussitôt !")
        res = 27
    else:
        victoire: bool = combat_vampire(gameState)
        if victoire:
            res = 27
        else:
            res = -1

    return res
