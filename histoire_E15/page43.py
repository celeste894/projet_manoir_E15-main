def page43(gameState: dict) -> int:
    """Page 43 : Fin 2 — Le Héros d'Halloween (fin secrète complète)."""
    res: int = -2

    print("\n=== FIN 2 : LE HÉROS D'HALLOWEEN ===")
    print(f"Incroyable {gameState['nom']} ! Non seulement vous avez ouvert le portail,")
    print("mais en vainquant le Dragon et en résolvant la Machine de Turing,")
    print("vous avez brisé la malédiction du Manoir E15 !")
    if gameState["prof_present"]:
        print("Votre prof d'info vous félicite : « 20/20 pour ce TP grandeur nature ! »")

    res = 0
    return res
