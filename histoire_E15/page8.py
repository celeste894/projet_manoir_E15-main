from OUTILS.saisie import demander_choix


def page8(gameState: dict) -> int:
    """Page 8 : Le couloir des torches menant au Sphinx ou à un tunnel étroit."""
    res: int = -2

    print("Vous avancez dans un long couloir éclairé par des torches.")
    print("1 - Suivre la lumière principale vers une grande salle")
    print("2 - Se faufiler par un petit conduit étroit creusé sur le côté")
    choix: str = demander_choix(["1", "2"])

    if choix == "1":
        res = 9
    else:
        res = 10

    return res
