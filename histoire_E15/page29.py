from OUTILS.saisie import demander_choix


def page29(gameState: dict) -> int:
    """Page 29 : Le grand escalier menant à l'étage."""
    res: int = -2

    if "Clé d'Or" in gameState["inventaire"]:
        print("Vous possédez déjà la Clé d'Or de l'étage.")
        print("1 - Retourner au Grand Hall")
        print("2 - Remonter à l'étage malgré tout")
        choix: str = demander_choix(["1", "2"])
        if choix == "1":
            res = 5
        else:
            res = 30
    else:
        print("Vous gravissez les marches grinçantes du grand escalier...")
        res = 30

    return res
