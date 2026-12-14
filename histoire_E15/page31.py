from OUTILS.saisie import demander_choix


def page31(gameState: dict) -> int:
    """Page 31 : Choix du rayon à explorer dans la bibliothèque interdite."""
    res: int = -2

    print("Vous êtes dans la bibliothèque interdite. Deux rayonnages attirent votre regard :")
    print("1 - Le rayon Informatique & Logique")
    print("2 - Le rayon Bestiaire & Alchimie")
    choix: str = demander_choix(["1", "2"])

    if choix == "1":
        res = 32
    else:
        res = 33

    return res
