from OUTILS.saisie import demander_choix


def page22(gameState: dict) -> int:
    """Page 22 : Effet du muffin rouge — le joueur devient géant."""
    res: int = -2

    print("CRAC ! Votre tête frôle le plafond : vous êtes devenu GÉANT !")
    if gameState["taille"] != "geante":
        gameState["taille"] = "geante"
        gameState["force"] = gameState["force"] + 8
    print(f"Votre force augmente considérablement ({gameState['force']}) !")
    print("1 - Garder cette taille gigantesque et avancer")
    print("2 - Croquer le muffin bleu pour espérer retrouver votre taille normale")
    choix: str = demander_choix(["1", "2"])

    if choix == "1":
        res = 24
    else:
        gameState["taille"] = "normale"
        gameState["force"] = gameState["force"] - 8
        print("Vous retrouvez votre taille normale.")
        res = 24

    return res
