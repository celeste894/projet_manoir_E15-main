from OUTILS.saisie import demander_choix


def page6(gameState: dict) -> int:
    """Page 6 : Descente vers l'Aile Ouest (vérifie la présence de la lampe torche)."""
    res: int = -2

    if "Clé de Fer" in gameState["inventaire"]:
        print("Vous avez déjà récupéré la Clé de Fer dans l'Aile Ouest.")
        print("1 - Retourner au Grand Hall")
        print("2 - Redescendre quand même dans les souterrains")
        choix: str = demander_choix(["1", "2"])
        if choix == "1":
            res = 5
        else:
            res = 7
    else:
        print("Vous empruntez l'escalier en pierre menant aux souterrains...")
        if "lampe torche" in gameState["inventaire"]:
            print("Grâce à votre lampe torche, vous évitez de tomber et de vous blesser!")
            res = 7
        else:
            print("Il fait noir, on ne voit strictement rien! Vous trébuchez et perdez 2 PV.")
            gameState["vie"] = gameState["vie"] - 2
            print(f"PV restants : {gameState['vie']}")
            if gameState["vie"] <= 0:
                res = -1
            else:
                res = 7

    return res
