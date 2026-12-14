from ASCII.ascii_manoir import ascii_manoir
from OUTILS.saisie import demander_choix


def menu() -> dict:
    """
    Initialise la partie : demande le nom du joueur, le niveau de difficulté,
    et crée le dictionnaire gameState transmis à toutes les pages.

    Retour :
        res (dict) : dictionnaire contenant l'état initial du jeu.
    """
    ascii_manoir()
    print("=== LA NUIT D'HALLOWEEN AU MANOIR E15 ===")

    # Saisie du nom avec vérification qu'il n'est pas vide
    nom: str = input("Quel est votre prénom ? ").strip()
    while nom == "":
        print("Veuillez entrer un prénom non vide.")
        nom = input("Quel est votre prénom ? ").strip()

    # Choix du mode de difficulté pour ajuster les statistiques de départ
    print("\nChoisissez votre niveau de difficulté :")
    print("1 - Explorateur (15 PV, 7 Force)")
    print("2 - Cauchemar   (11 PV, 6 Force)")
    difficulte: str = demander_choix(["1", "2"])

    vie_depart: int = 15
    force_depart: int = 7
    if difficulte == "2":
        vie_depart = 11
        force_depart = 6

    # Création du dictionnaire principal gameState (types primitifs + listes + dictionnaires)
    res: dict = {
        "nom": nom,
        "vie": vie_depart,
        "vie_max": vie_depart,
        "force": force_depart,
        "taille": "normale",
        "prof_present": False,
        "inventaire": [],
        "indices": {
            "chiffre_1": "?",
            "chiffre_2": "?",
            "chiffre_3": "?",
        },
        "plan_manoir": [
            ["Aile Ouest", "Antre Sphinx", "Crypte"],
            ["Grand Hall", "Vestibule", "Portail"],
            ["Aile Est", "Cuisine", "Tour Dragon"],
        ],
    }

    print(f"\nBienvenue {res['nom']} ! PV : {res['vie']} | Force : {res['force']}\n")
    return res
