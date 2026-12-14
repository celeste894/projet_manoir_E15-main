from OUTILS.saisie import demander_choix


def page12(gameState: dict) -> int:
    """Page 12 : Entrée de la crypte et apparition de la chauve-souris géante."""
    res: int = -2

    print("Vous entrez dans une crypte glaciale. Une chauve-souris géante fond sur vous !")
    print("1 - Affronter la créature")
    print("2 - Tenter de sprinter sous la herse du fond")
    choix: str = demander_choix(["1", "2"])

    if choix == "1":
        res = 13
    else:
        res = 14

    return res
