from OUTILS.saisie import demander_choix


def page15(gameState: dict) -> int:
    """Page 15 : Chambre forte souterraine — obtention de la Clé de Fer et du 1er chiffre."""
    res: int = -2

    print("Vous découvrez un coffre en fer forgé au milieu de la pièce.")
    if "Clé de Fer" not in gameState["inventaire"]:
        gameState["inventaire"].append("Clé de Fer")
    gameState["indices"]["chiffre_1"] = "1"

    print("Vous obtenez : [Clé de Fer] !")
    print("Gravé sur le couvercle, vous lisez le 1er chiffre du code final : 1")
    print("\n1 - Emprunter l'escalier de service pour remonter")
    choix: str = demander_choix(["1"])
    if choix == "1":
        res = 16

    return res
