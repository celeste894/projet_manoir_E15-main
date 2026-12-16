from OUTILS.saisie import demander_choix


def page39(gameState: dict) -> int:
    """Page 39 : Trésor de la tour — obtention de la Clé d'Or et du 3e chiffre."""
    res: int = -2

    print("Derrière le dragon vaincu brille un piédestal doré !")
    if "Clé d'Or" not in gameState["inventaire"]:
        gameState["inventaire"].append("Clé d'Or")
    gameState["indices"]["chiffre_3"] = "6"
    
    print("Vous obtenez : [Clé d'Or] !")
    print("Gravé dans l'or du piédestal, vous lisez le 3e et dernier chiffre : 6")
    print("\n1 - Redescendre au Grand Hall pour ouvrir le Portail Final")
    choix: str = demander_choix(["1"])
    if choix == "1":
        res = 5

    return res
