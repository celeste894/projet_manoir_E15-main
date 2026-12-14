from OUTILS.epreuves import afficher_grille, activer_case_grille, verifier_grille_turing
from OUTILS.saisie import demander_entier_borne, demander_choix


def page36(gameState: dict) -> int:
    """Page 36 : Manipulation interactive d'une liste de listes (ruban 3x3 de Turing)."""
    res: int = -2

    # Initialisation de la matrice 3x3 (liste de listes)
    ruban: list = [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
    ]

    print("\nÉtat initial de la mémoire (3x3) :")
    afficher_grille(ruban)
    print("Vous devez activer exactement 2 cases pour valider la séquence.")

    # Première case activée par le joueur
    l1: int = demander_entier_borne("Première case - Ligne (1 à 3) : ", 1, 3)
    c1: int = demander_entier_borne("Première case - Colonne (1 à 3) : ", 1, 3)
    activer_case_grille(ruban, l1 - 1, c1 - 1)

    # Deuxième case activée par le joueur
    l2: int = demander_entier_borne("Deuxième case - Ligne (1 à 3) : ", 1, 3)
    c2: int = demander_entier_borne("Deuxième case - Colonne (1 à 3) : ", 1, 3)
    activer_case_grille(ruban, l2 - 1, c2 - 1)

    print("\nÉtat final de la mémoire :")
    afficher_grille(ruban)

    if verifier_grille_turing(ruban):
        print("BIP-BIP ! Séquence validée ! La porte blindée de la tour se déverrouille !")
        if "turing_resolu" not in gameState["inventaire"]:
            gameState["inventaire"].append("turing_resolu")
        res = 37
    else:
        print("BZZZT ! Mauvaise séquence ! Vous recevez une décharge électrique (-2 PV).")
        gameState["vie"] = gameState["vie"] - 2
        if gameState["vie"] <= 0:
            res = -1
        else:
            print("1 - Réessayer de programmer la machine")
            print("2 - Forcer la porte de la tour malgré l'alarme")
            choix: str = demander_choix(["1", "2"])
            if choix == "1":
                res = 36
            else:
                res = 37

    return res
