"""
Fonctions annexes gérant les combats au tour par tour.
Chaque fonction retourne un booléen (True si victoire, False si défaite)
et met à jour directement les points de vie dans gameState.
"""

from OUTILS.saisie import demander_choix


def combat(gameState: dict, monstre: dict) -> bool:
    """
    Déroule un combat générique tour par tour entre le héros et un monstre.

    Paramètres :
        gameState (dict) : état actuel du joueur ("nom", "vie", "force").
        monstre (dict)   : caractéristiques de l'ennemi ("nom", "vie", "force").
    Retour :
        res (bool) : True si le héros survit et bat le monstre, False sinon.
    """
    res: bool = False
    vie_monstre: int = monstre["vie"]
    nom_monstre: str = monstre["nom"]
    force_monstre: int = monstre["force"]

    print(f"\n--- COMBAT CONTRE : {nom_monstre.upper()} ---")
    print(f"{nom_monstre} : {vie_monstre} PV | Force : {force_monstre}")
    print(f"{gameState['nom']} : {gameState['vie']} PV | Force : {gameState['force']}")

    # Le combat continue tant que les deux combattants ont au moins 1 PV
    while gameState["vie"] > 0 and vie_monstre > 0:
        print("\nQue faites-vous ?")
        print("1 - Attaquer de front")
        print("2 - Se défendre et contre-attaquer (réduit les dégâts subis)")
        action: str = demander_choix(["1", "2"])

        if action == "1":
            # Attaque directe : dégâts complets infligés et subis
            vie_monstre = vie_monstre - gameState["force"]
            print(f"Vous frappez {nom_monstre} et lui infligez {gameState['force']} dégâts !")
            if vie_monstre > 0:
                gameState["vie"] = gameState["vie"] - force_monstre
                print(f"{nom_monstre} riposte ! Vous perdez {force_monstre} PV.")
        else:
            # Posture défensive : dégâts réduits des deux côtés (minimum 1)
            degats_hero: int = gameState["force"] - 2
            if degats_hero < 1:
                degats_hero = 1
            degats_ennemi: int = force_monstre - 2
            if degats_ennemi < 1:
                degats_ennemi = 1

            vie_monstre = vie_monstre - degats_hero
            print(f"Vous parez et contre-attaquez : {degats_hero} dégâts infligés !")
            if vie_monstre > 0:
                gameState["vie"] = gameState["vie"] - degats_ennemi
                print(f"Votre garde absorbe une partie du coup : -{degats_ennemi} PV.")

        # Affichage de l'état des points de vie après le tour
        if vie_monstre < 0:
            vie_monstre = 0
        if gameState["vie"] < 0:
            gameState["vie"] = 0
        print(f"Bilan du tour -> Vos PV : {gameState['vie']} | PV {nom_monstre} : {vie_monstre}")

    # Détermination de l'issue du combat
    if gameState["vie"] > 0:
        print(f"Victoire ! Vous avez vaincu {nom_monstre} !\n")
        res = True
    else:
        print(f"Défaite... {nom_monstre} a eu raison de vous.\n")
        res = False

    return res


def combat_chauve_souris(gameState: dict) -> bool:
    """Lance un combat contre une chauve-souris géante."""
    monstre: dict = {"nom": "Chauve-souris géante", "vie": 10, "force": 3}
    res: bool = combat(gameState, monstre)
    return res


def combat_vampire(gameState: dict) -> bool:
    """Lance un combat contre un vampire mineur."""
    monstre: dict = {"nom": "Vampire mineur", "vie": 12, "force": 4}
    res: bool = combat(gameState, monstre)
    return res


def combat_dragon(gameState: dict) -> bool:
    """Lance un combat contre le dragon gardien de la tour."""
    monstre: dict = {"nom": "Dragon du Manoir", "vie": 18, "force": 5}
    res: bool = combat(gameState, monstre)
    return res
