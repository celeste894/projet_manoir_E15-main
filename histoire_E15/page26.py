from ASCII.ascii_vampire import ascii_vampire
from OUTILS.combat import combat_vampire


def page26(gameState: dict) -> int:
    """Page 26 : La momie codeuse."""
    res: int = -2

    print("un bout de papier toilette traîne sur le sol, il se prolonge jusque derrière une porte.")
    print("Intrigué vous l'ouvrez, un immense tas de papier toilettes longe sur le sol.")
    print("Le tas commence à bouger et se retourne. C'est enfaite une momie qui vous fait face.")
    print("Elle a l'air en colère, tu as marché sur le PQ")
    print("Momie: Si tu veux me remettre de bonne humeur et que je te laisse passer il va falloir trouver le bon code à cette Turing machine.")
    print("Je suis une ancienne mamie codeuse et j'adore résoudre des nightmare.")
    ascii_turingmachine()
    print("Que")


    res = 27

    return res
