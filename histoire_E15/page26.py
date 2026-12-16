
def page26(gameState: dict) -> int:
    """Page 26 : La momie codeuse."""
    res: int = -2

    print("un bout de papier toilette traîne sur le sol, il se prolonge jusque derrière une porte.")
    print("Intrigué vous l'ouvrez, un immense tas de papier toilettes longe sur le sol.")
    print("Le tas commence à bouger et se retourne. C'est enfaite une momie qui vous fait face.")
    print("Elle a l'air en colère, tu as marché sur le PQ")
    print("Momie: Je suis une ancienne mamie codeuse et j'adore résoudre des nightmare, malheursement j'ai été transformée en momie.")
    print("Momie: Il va falloir trouver le bon code à cette Turing machine pour me délivrer sinon c'est toi qui vas vivre un nightmare.")
    print("Momie: Pour cela tu n'auras que 3 chances. A vos crayons! Je pense qu'une feuille serait bien utile.")
    print("")
    print("A: valeur ? comparée à 3      ?<3  ?=3  ?>3")
    print("B: valeur ? comparée à °      ?<°  ?=°  ?>° ")
    print("C: somme des valeurs # et ? comparée à 6   #+?<6  #+?=6   #+?>6")
    print("D: vérifie s'il y a une valeur présente exactement 2 fois")
    print("")
    print("#  ?  °      A B C D")
    print("3  5  3      V X   X")
    print("1  4  4        X X  ")
    print("2  4  5          X")
    print("")
    if gameState["prof_present"]:
            print("Heuresement que vous êtes accompagnez du prof d'info. En plus d'être beau, il est aussi très intelligent.")
            print("Celui-ci ajuste ses lunettes (s'il en a): « Facile ! En 2 secondes c'est plié, le code est 345 »")
    print("Momie: Alors, as-tu réussi à trouver le bon code?")
    i: int=0
    while i != 3:
        choix: str = input("> ")
        if choix == "345":
            print(f"Momie: Bien joué! C'est la 1ère fois que cette turing machine a été résolue.")
            print("Momie: Je suis enfin délivrée du sort qui m'abattait depuis des siècles")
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
