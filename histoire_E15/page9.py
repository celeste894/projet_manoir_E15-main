from ASCII.ascii_sphinx import ascii_sphinx
from OUTILS.epreuves import poser_enigme_chiffre


def page9(gameState: dict) -> int:
    """Page 9 : La caverne du Sphinx et son énigme en 3 essais maximum."""
    res: int = -2

    ascii_sphinx()
    print("Le Sphinx de Thèbes prend vie et vous barre le passage !")
    print("« Réponds à ma devinette en 3 essais maximum, ou subis ma colère ! »")

    question: str = "Quel est le nombre préféré des vampires ?"
    reussite: bool = poser_enigme_chiffre(question, "109" or "100" , 3)

    if reussite:
        print("Le Sphinx incline la tête : « Bravo, mortel. Passe ! »")
        res = 11
    else:
        print("Le Sphinx frappe le sol de sa patte ! Vous perdez 3 PV et êtes projeté dans un tunnel.")
        gameState["vie"] = gameState["vie"] - 3
        if gameState["vie"] <= 0:
            res = -1
        else:
            res = 10

    return res
