from OUTILS.combat import combat_chauve_souris


def page13(gameState: dict) -> int:
    """Page 13 : Combat contre la chauve-souris géante via OUTILS/combat.py."""
    res: int = -2

    victoire: bool = combat_chauve_souris(gameState)
    if victoire:
        res = 15
    else:
        res = -1

    return res
