"""
ascii_turing : banniere et animation ASCII pour la devinette Machine de Turing.

Necessite un terminal qui gere les couleurs ANSI (VS Code, Windows Terminal,
Linux, macOS). Sinon, une version texte simple est affichee.
"""

import os
import random
import sys
import time

# Palette (R, V, B) : fond violet nuit, jaune (1er), violet (2e), bleu (3e)
PALETTE_TURING = [
    (13, 2, 34),     # 0 : fond sombre
    (245, 200, 45),  # 1 : jaune
    (175, 85, 245),  # 2 : violet
    (55, 195, 245),  # 3 : bleu
]

# Ruban / bande pixel art (deux lignes de pixels par ligne de terminal)
RUBAN_TURING = [
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "011111002222220033333300111111002222220033333300111111002222220033333300",
    "010001002000200030003000100010002000200030003000100010002000200030003000",
    "011111002222220033333300111111002222220033333300111111002222220033333300",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "011011002200220033003300110011002200220033003300110011002200220033003300",
]

# Police 5 x 7 pour le titre TURING
POLICE = {
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."],
}

FOND_TEXTE = PALETTE_TURING[0]
DEGRADE_TEXTE = [
    PALETTE_TURING[1],  # jaune
    PALETTE_TURING[2],  # violet
    PALETTE_TURING[3],  # bleu
    (150, 220, 255),    # bleu clair
]
COULEUR_BRUIT = (95, 45, 130)
SIGNES = "012345<>="

VERSION_SIMPLE = """
  ####### #     # ######  ### #     #  #####
     #    #     # #     #  #  ##    # #     #
     #    #     # #     #  #  # #   # #
     #    #     # ######   #  #  #  # #  ####
     #    #     # #   #    #  #   # # #     #
     #    #     # #    #   #  #    ## #     #
     #     #####  #     # ### #     #  #####
"""


def couleurs_disponibles() -> bool:
    """True si le terminal sait afficher les couleurs ANSI."""
    res = False
    if not os.environ.get("NO_COLOR") and sys.stdout.isatty():
        if os.name == "nt":
            os.system("")
        res = True
    return res


def fg(c: tuple) -> str:
    """Code ANSI pour la couleur du texte."""
    return f"\033[38;2;{c[0]};{c[1]};{c[2]}m"


def bg(c: tuple) -> str:
    """Code ANSI pour la couleur du fond."""
    return f"\033[48;2;{c[0]};{c[1]};{c[2]}m"


RESET = "\033[0m"


def afficher_ruban() -> None:
    """Dessine le ruban de cellules colorées ligne par ligne."""
    largeur = len(RUBAN_TURING[0])
    for y in range(0, len(RUBAN_TURING), 2):
        haut = RUBAN_TURING[y]
        bas = RUBAN_TURING[y + 1]
        ligne = ""
        for x in range(largeur):
            ligne += fg(PALETTE_TURING[int(haut[x])]) + bg(PALETTE_TURING[int(bas[x])]) + "▀"
        print(ligne + RESET)
        time.sleep(0.03)


def ligne_vide(largeur: int) -> list:
    """Retourne une ligne vide de la grille."""
    return [False for _ in range(largeur)]


def grille_titre(largeur: int, mot: str = "TURING") -> list:
    """Retourne la grille centrée des cases pleines (True) du mot."""
    res = [ligne_vide(largeur)]
    for rang in range(7):
        motif = ""
        for i in range(len(mot)):
            if i > 0:
                motif += "."
            motif += POLICE[mot[i]][rang]
        large = "".join(c * 2 for c in motif)
        marge = max(0, (largeur - len(large)) // 2)
        large = "." * marge + large
        res.append([x < len(large) and large[x] == "#" for x in range(largeur)])
    res.append(ligne_vide(largeur))
    return res


def image_titre(grille: list, signes: list, seuils: list, progression: float) -> list:
    """Construit une image du titre ; progression va de 0 (bruit) à 1 (révélé)."""
    res = []
    nb_couleurs = len(DEGRADE_TEXTE)
    for y in range(len(grille)):
        couleur = DEGRADE_TEXTE[min(y * nb_couleurs // len(grille), nb_couleurs - 1)]
        ligne = bg(FOND_TEXTE)
        for x in range(len(grille[y])):
            plein = grille[y][x]
            if plein and seuils[y][x] <= progression:
                ligne += fg(couleur) + signes[y][x]
            elif plein or random.random() > progression + 0.3:
                ligne += fg(COULEUR_BRUIT) + random.choice(SIGNES)
            else:
                ligne += " "
        res.append(ligne + RESET)
    return res


def afficher_titre(largeur: int, mot: str = "TURING") -> None:
    """Fait apparaître le titre au milieu de symboles aléatoires."""
    grille = grille_titre(largeur, mot)
    signes = [[random.choice(SIGNES) for _ in range(len(grille[y]))] for y in range(len(grille))]
    seuils = [[random.random() for _ in range(len(grille[y]))] for y in range(len(grille))]

    etapes = 18
    for etape in range(etapes + 1):
        lignes = image_titre(grille, signes, seuils, etape / etapes)
        if etape > 0:
            print(f"\033[{len(lignes)}A", end="")
        print("\n".join(lignes))
        time.sleep(0.05)


def ascii_turing() -> None:
    """Affiche l'écran ASCII complet de la devinette Turing."""
    if couleurs_disponibles():
        print()
        afficher_ruban()
        afficher_titre(len(RUBAN_TURING[0]), "TURING")
        print()
    else:
        print(VERSION_SIMPLE)


if __name__ == "__main__":
    ascii_turing()