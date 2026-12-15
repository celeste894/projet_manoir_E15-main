from ASCII.ascii_vampire import ascii_vampire
from OUTILS.combat import combat_vampire


def page26(gameState: dict) -> int:
    """Page 26 : La momie codeuse."""
    res: int = -2

    print("un bout de papier toilette traîne sur le sol, il se prolonge jusque derrière une porte.")
    print("Intrigué vous l'ouvrez, un immense tas de papier toilettes longe sur le sol.")
    print("Le tas commence à bouger et se retourne. C'est enfaite une momie qui vous fait face.")
    print("Elle a l'air en colère, tu as marché sur le PQ")
    print("Momie: Je suis une ancienne mamie codeuse et j'adore résoudre des nightmare, malheursement j'ai été transformée en momie.")
    print("Momie: Il va falloir trouver le bon code à cette Turing machine pour me délivrer sinon c'est toi qui vas vivre un nightmare.")
    print("Pour cela tu n'auras que 3 chances. A vos crayons! Je pense qu'une feuille serait bien utile")
    ascii_turingmachine()
    print("Alors, as-tu réussi à trouver le bon code?")
    i: int=0
    while i != 3:
        choix: str = input("> ")
        if choix == "345":
            print(f"Bien joué! C'est la 1ère fois que cette turing machine a été résolue.")
            print("Je suis enfin délivrée du sort qui m'abattait depuis des siècles")
            print("(Eh oui, vous ne pensiez pas qu'il y avait déjà des turing à l'époque des pharaons, eh bien maintenant vous savez)")
            i=3
        else:
            print("Réponse invalide.")
            i=i+1
            print("Il vous reste plus que", 3-i ,"tentatives")
            gameState["vie"] = gameState["vie"] - 1
            print(f"Votre vie passe à {gameState['vie']}.")
    print("Vous pouvez passer à la porte suivante.")


    res = 27

    return res
