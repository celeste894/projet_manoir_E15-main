from OUTILS.saisie import demander_choix


def page27(gameState: dict) -> int:
    """Page 27 : L'office du majordome — obtention de la Clé d'Argent et du 2e chiffre."""
    res: int = -2

    print("Vous atteignez l'office du majordome.")
    
    if "Clé d'Argent" not in gameState["inventaire"]:
        gameState["inventaire"].append("Clé d'Argent")
    gameState["indices"]["chiffre_2"] = "0"

    print("Vous récupérez : [Clé d'Argent] !")
    print("Gravé sous un plateau en argent, vous lisez le 2e chiffre du code : 0")
    print("\n1 - Prendre le couloir Est pour revenir vers le hall")
    choix: str = demander_choix(["1"])
    if choix == "1":
        res = 28

    return res
