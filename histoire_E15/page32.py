from OUTILS.epreuves import fouiller_liste


def page32(gameState: dict) -> int:
    """Page 32 : Fouille du rayon Informatique pour trouver le manuel de Turing."""
    res: int = -2

    print("Vous parcourez les ouvrages du rayon Informatique :")
    livres: list = ["Histoire du Binaire", "Manuel de Turing", "Syntaxe Python"]
    trouve: bool = fouiller_liste(livres, "Manuel de Turing")

    if trouve:
        print("\nVous trouvez le [Manuel de Turing] !")
        print("Une note indique : « Pour activer la machine, allumez le centre (2,2) et sa droite (2,3). »")
        if "notes de Turing" not in gameState["inventaire"]:
            gameState["inventaire"].append("notes de Turing")

    res = 34
    return res
