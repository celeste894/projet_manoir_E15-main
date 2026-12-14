from OUTILS.epreuves import afficher_statut
from OUTILS.saisie import demander_choix


def page5(gameState: dict) -> int:
    """Page 5 : Le Grand Hall (hub central reliant les 3 ailes et la sortie)."""
    res: int = -2

    print("\n=== LE GRAND HALL ===")
    afficher_statut(gameState)
    print("Quatre directions s'offrent à vous :")
    print("1 - Aile Ouest : Les Souterrains et le Sphinx")
    print("2 - Aile Est   : La Galerie des Portraits et les Cuisines")
    print("3 - L'Étage    : La Bibliothèque et la Tour")
    print("4 - Le Portail Principal (Sortie du manoir)")
    choix: str = demander_choix(["1", "2", "3", "4"])

    if choix == "1":
        res = 6
    elif choix == "2":
        res = 17
    elif choix == "3":
        res = 29
    else:
        res = 40

    return res
