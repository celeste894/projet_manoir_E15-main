from OUTILS.saisie import demander_choix


def page24(gameState: dict) -> int:
    """Page 24 : Passage de l'arrière-cuisine selon la taille et l'équipement."""
    res: int = -2

    print("Deux accès mènent à l'office : une lourde porte blindée et une trappe vers le cellier.")
    if gameState["taille"] == "geante":
        print("Grâce à votre taille de géant, vous arrachez la porte blindée d'une seule main !")
        res = 27
    elif gameState["taille"] == "minuscule":
        print("Tout petit, vous passez directement sous la porte blindée !")
        gameState["taille"] = "normale"
        print("L'effet du muffin bleu se dissipe : vous reprenez votre taille normale.")
        res = 27
    else:
        print("1 - Tenter de forcer la porte blindée")
        print("2 - Descendre par la trappe du cellier")
        choix: str = demander_choix(["1", "2"])
        if choix == "1":
            if "matraque" in gameState["inventaire"]:
                print("Vous faites levier avec votre matraque et ouvrez la porte !")
                res = 27
            else:
                print("La porte résiste et vous vous blessez l'épaule (-1 PV). Vous passez par le cellier.")
                gameState["vie"] = gameState["vie"] - 1
                if gameState["vie"] <= 0:
                    res = -1
                else:
                    res = 26
        else:
            res = 26

    return res
