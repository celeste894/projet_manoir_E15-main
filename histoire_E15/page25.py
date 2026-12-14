def page25(gameState: dict) -> int:
    """Page 25 : Traversée du conduit d'aération en taille minuscule."""
    res: int = -2

    print("Vous avancez dans le conduit d'aération métallique et évitez le cellier gardé !")
    print("À la sortie du conduit, l'effet du muffin bleu prend fin : vous reprenez votre taille normale.")
    gameState["taille"] = "normale"

    res = 27
    return res
