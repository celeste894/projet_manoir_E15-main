def page43(gameState: dict) -> int:
    """Page 43 : Fin — Victoire."""
    res: int = -2

    print("\n=== VICTOIRE ===")
    print(f"Incroyable {gameState['nom']} ! Non seulement vous avez ouvert le portail,")
    print("mais en vainquant le Dragon et en résolvant les énigmes,")
    print("vous avez brisé la malédiction du Manoir!")
    if gameState["prof_present"]:
        print("Votre prof d'info vous félicite : « Que d'aventures! J'ai été très amusé et impressionné, 20/20 immédiat pour votre géni en code ! »")
    else:
        print("Votre prof d'info vous attend à la sortie et vous remercie de ne pas l'avoir ammené dedans et vous gratifie donc d'un 20/20.")

    res = 0
    return res
