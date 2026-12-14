from OUTILS.saisie import demander_choix


def page17(gameState: dict) -> int:
    """Page 17 : Entrée de l'Aile Est — La Galerie des Portraits."""
    res: int = -2

    if "Clé d'Argent" in gameState["inventaire"]:
        print("Vous avez déjà récupéré la Clé d'Argent dans l'Aile Est.")
        print("1 - Retourner au Grand Hall")
        print("2 - Explorer à nouveau l'Aile Est")
        choix: str = demander_choix(["1", "2"])
        if choix == "1":
            res = 5
        else:
            res = 18
    else:
        print("Vous entrez dans une galerie .")
        res = 18

    return res
