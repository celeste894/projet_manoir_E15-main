from OUTILS.epreuves import fouiller_liste
from OUTILS.saisie import demander_choix


def page3(gameState: dict) -> int:
    """Page 3 : Fouille du vestibule et découverte de la lampe torche."""
    res: int = -2

    print("Vous ouvrez un vieux coffre en bois dans le vestibule sombre :")
    objets_coffre: list = ["vieux manteau", "parapluie cassé", "lampe torche"]
    trouve: bool = fouiller_liste(objets_coffre, "lampe torche")

    if trouve:
        print("\nVous repérez une lampe torche encore fonctionnelle !")
        print("1 - Prendre la lampe torche")
        print("2 - La laisser sur place")
        choix: str = demander_choix(["1", "2"])
        if choix == "1":
            gameState["inventaire"].append("lampe torche")
            print("Lampe torche ajoutée à votre inventaire.")
        else:
            print("Vous décidez de continuer dans la pénombre.")

    res = 4
    return res
