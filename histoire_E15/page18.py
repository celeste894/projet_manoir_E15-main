from OUTILS.saisie import demander_choix
from ASCII.ascii_draculora import ascii_draculora

def page18(gameState: dict) -> int:
    """Page 18 : Rencontre avec Laura (Draculora) dans la galerie."""
    res: int = -2

    ascii_draculora()
    print("Une jeune femme pâle surgit derrière un rideau :")
    print("« Aidez-moi ! Je suis Laura Dracu, enfermée ici depuis des heures ! »")
    print(f"« Si nous faisons équipe, {gameState['nom']}, nous sortirons plus vite. »")
    print("1 - Accepter de faire équipe avec elle")
    print("2 - Refuser prudemment et fouiller le guéridon voisin")
    choix: str = demander_choix(["1", "2"])

    if choix == "1":
        res = 19
    else:
        res = 20

    return res
