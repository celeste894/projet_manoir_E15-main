from ASCII.ascii_dragon import ascii_dragon
from OUTILS.combat import combat_dragon


def page38(gameState: dict) -> int:
    """Page 38 : Affrontement contre le Dragon du Manoir."""
    res: int = -2

    ascii_dragon()
    print("Le Dragon du Manoir déploie ses ailes et crache une gerbe d'étincelles !")
    victoire: bool = combat_dragon(gameState)

    if victoire:
        if "dragon_vaincu" not in gameState["inventaire"]:
            gameState["inventaire"].append("dragon_vaincu")
        res = 39
    else:
        res = -1

    return res
