from ASCII.ascii_manoir import ascii_manoir
from OUTILS.saisie import demander_choix

      
def page2(gameState: dict) -> int:
    """Page 2 : Arrivée devant le manoir et fermeture de la porte d'entrée."""
    res: int = -2

    ascii_manoir()
    print("Vous poussez la lourde grille rouillée et franchissez le seuil du Manoir.")
    print("CLAC ! La porte d'entrée se referme brutalement derrière vous et se verrouille !")
    print("Un rire glacial résonne dans les murs : « Personne ne sort sans les trois clés... »")
    print("\nQue faites-vous ?")
    print("1 - Fouiller le vestibule près de l'entrée")
    print("2 - Avancer directement vers le centre du hall")
    choix: str = demander_choix(["1", "2"])

    if choix == "1":
        res = 3
    else:
        res = 4

    return res
