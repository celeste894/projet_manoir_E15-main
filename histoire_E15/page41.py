from OUTILS.epreuves import poser_enigme_chiffre


def page41(gameState: dict) -> int:
    """Page 41 : Épreuve du digicode final à 3 chiffres et orientation vers la fin."""
    res: int = -2
    reussite: bool = poser_enigme_chiffre("Entrez le code secret à 3 chiffres :","666", 3)

    if not reussite:
        print("ALARME DÉCLENCHÉE ! Des barreaux d'acier retombent et vous enferment à jamais...")
        res = -1
    else:
        # Orientation vers l'une des 3 fins de sortie selon le parcours du joueur
        if gameState["taille"] == "geante":
            res = 44
        elif "dragon_vaincu" in gameState["inventaire"] and "turing_resolu" in gameState["inventaire"]:
            res = 43
        else:
            res = 42

    return res
