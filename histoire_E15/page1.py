from OUTILS.saisie import demander_choix


def page1(gameState: dict) -> int:
    """Page 1 : Le soir du 31 octobre et le choix de l'équipement de départ."""
    res: int = -2

    print(f"{gameState['nom']}, nous sommes le 31 octobre à 23h30...")
    print("Vous êtes devant la forêt qui mène à un manoir abandonné, réputé hanté.")
    print("Que décidez-vous de faire ?")
    print("1 - Retourner chez vous au chaud regarder un film")
    print("2 - Aller dans la forêt vers le manoir")
    choix: str = demander_choix(["1", "2"])

    if choix == "1":
        # bon choix, vous gagnez (page 45)
        res = 45
    else:
        print("\nAvant de partir, vous prenez un seul élément avec vous :")
        print("1 - Une matraque (+3 Force)")
        print("2 - Votre prof d'informatique (débloque des indices logiques)")
        print("3 - Une trousse de soin (+4 PV max)")
        equipement: str = demander_choix(["1", "2", "3"])

        if equipement == "1":
            gameState["inventaire"].append("matraque")
            gameState["force"] = gameState["force"] + 3
            print(f"Vous prenez la matraque. Votre force passe à {gameState['force']}.")
        elif equipement == "2":
            gameState["inventaire"].append("prof d'info")
            gameState["prof_present"] = True
            print("Le prof d'info vous accompagne avec sa craie et son polycopié de Python !")
        else:
            gameState["inventaire"].append("trousse de soin")
            gameState["vie_max"] = gameState["vie_max"] + 4
            gameState["vie"] = gameState["vie"] + 4
            print(f"Vous prenez la trousse de soin. Vos PV passent à {gameState['vie']}.")

        res = 2

    return res
