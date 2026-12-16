from OUTILS.epreuves import afficher_grille
from OUTILS.saisie import demander_choix


def page4(gameState: dict) -> int:
    """Page 4 : Lecture du parchemin et affichage du plan du manoir (liste de listes)."""
    res: int = -2

    print("Sur une table au centre du hall se trouve un parchemin jauni :")
    print(f"« Bienvenue {gameState['nom']}. Pour ouvrir le Portail Final, réunissez :")
    print("  - La Clé de Fer (Aile Ouest)")
    print("  - La Clé d'Argent (Aile Est)")
    print("  - La Clé d'Or (Étage)")
    print("  ainsi que les 3 chiffres du digicode gravés dans chaque aile. »")
    print("\nVoici le plan affiché au dos du parchemin :")
    afficher_grille(gameState["plan_manoir"])

    print("\n1 - Rejoindre le Grand Hall pour choisir votre direction")
    choix: str = demander_choix(["1"])
    if choix == "1":
        res = 5
        
    return res
