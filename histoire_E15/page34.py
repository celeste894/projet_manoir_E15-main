from OUTILS.saisie import demander_choix


def page34(gameState: dict) -> int:
    """Page 34 : Découverte du passage pivotant vers le bureau secret."""
    res: int = -2

    print("En tirant un livre relié de cuir rouge, la bibliothèque pivote !")
    print("Un bureau secret contenant une étrange machine mécanique apparaît.")
    print("1 - Entrer dans le bureau secret")
    choix: str = demander_choix(["1"])
    if choix == "1":
        res = 35

    return res
