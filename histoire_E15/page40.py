from OUTILS.saisie import demander_choix


def page40(gameState: dict) -> int:
    """Page 40 : Vérification des trois clés devant le Portail Principal."""
    res: int = -2

    cles_requises: list = ["Clé de Fer", "Clé d'Argent", "Clé d'Or"]
    cles_manquantes: list = []

    # Vérification de chaque clé dans l'inventaire du joueur
    for cle in cles_requises:
        if cle not in gameState["inventaire"]:
            cles_manquantes.append(cle)

    if len(cles_manquantes) == 0:
        print("Vous insérez la Clé de Fer, la Clé d'Argent et la Clé d'Or dans les trois serrures !")
        print("CLAC-CLAC-CLAC ! Les trois verrous tombent, dévoilant un digicode final.")
        res = 41
    else:
        print(f"Le portail reste bloqué ! Il vous manque : {cles_manquantes}")
        if gameState["taille"] == "geante":
            print("1 - Arracher carrément le portail grâce à votre force de géant !")
            print("2 - Retourner au Grand Hall chercher les clés")
            choix: str = demander_choix(["1", "2"])
            if choix == "1":
                res = 44
            else:
                res = 5
        else:
            print("1 - Retourner au Grand Hall pour explorer les autres ailes")
            choix: str = demander_choix(["1"])
            if choix == "1":
                res = 5

    return res
