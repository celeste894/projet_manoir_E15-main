def page20(gameState: dict) -> int:
    """Page 20 : Récompense de la prudence face à Draculora."""
    res: int = -2
    print(f"{gameState['nom']}: Je sais que c'est vous Draculora! Cet inversion de nom ne m'aura pas.")
    print("Dans votre poche se trouve un reste de gousse d'ail que vous brandissez face à elle.")
    print("« Tant pis pour vous ! » crie-t-elle en s'enfuyant dans l'ombre.")

    res = 21
    return res