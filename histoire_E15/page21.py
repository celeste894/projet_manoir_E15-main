from OUTILS.saisie import demander_choix


def page21(gameState: dict) -> int:
    """Page 21 : La cuisine enchantée et les deux muffins magiques."""
    res: int = -2

    print("Vous entrez dans une immense cuisine. Un lapin blanc file dans une grille d'aération !")
    print("Sur le plan de travail reposent deux muffins avec une étiquette :")
    print("« Le rouge permet de voir la vie en grand, le bleu l'inverse. »")
    print("1 - Manger le muffin rouge")
    print("2 - Manger le muffin bleu")
    print("3 - Ne toucher à aucun muffin")
    choix: str = demander_choix(["1", "2", "3"])

    if choix == "1":
        res = 22
    elif choix == "2":
        res = 23
    else:
        res = 24

    return res
