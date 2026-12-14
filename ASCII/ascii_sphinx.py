def ascii_sphinx() -> None:

import os
import random
import sys
import time

# Couleurs du sphinx (R, V, B) : fond sombre, sable, or, blanc chaud
PALETTE_SPHINX = [(20, 15, 30), (210, 140, 60), (245, 200, 80), (255, 240, 200)]

# Image du sphinx : chaque caractère est l'indice d'une couleur de PALETTE_SPHINX.
# Deux lignes de pixels sont dessinées dans une seule ligne du terminal.
SPHINX = [
    "000000000000000000000000000000001100000000000000000000000000000000000000",
    "000000000000000000000000000000112211000000000000000000000000000000000000",
    "000000000000000000000000000012233221000000000000000000000000000000000000",
    "000000000000000000000000000123333321000000000000000000000000000000000000",
    "000000000000000000000000001233333332100000000000000000000000000000000000",
    "000000000000000000000000012333333332100000000000000000000000000000000000",
    "000000000000000000000000113333333333110000000000000000000000000000000000",
    "000000000000000000000001233333333333210000000000000000000000000000000000",
    "000000000000000000000012333333333333321000000000000000000000000000000000",
    "000000000000000000000123333333333333321000000000000000000000000000000000",
    "000000000000000000001233333333333333332100000000000000000000000000000000",
    "000000000000000000012333333333333333332100000000000000000000000000000000",
    "000000000000000000123333333333333333332100000000000000000000000000000000",
    "000000000000000001233333333333333333333210000000000000000000000000000000",
    "000000000000000012333333333333333333333210000000000000000000000000000000",
    "000000000000000123333333333333333333333321000000000000000000000000000000",
    "000000000000001233333333333333333333333321000000000000000000000000000000",
    "000000000000012333333333333333333333333332100000000000000000000000000000",
    "000000000000123333333333333333333333333332100000000000000000000000000000",
    "000000000001233333333333333333333333333333210000000000000000000000000000",
    "000000000012333333333333333333333333333333210000000000000000000000000000",
    "000000000123333333333333333333333333333333321000000000000000000000000000",
    "000000001233333333333333333333333333333333332100000000000000000000000000",
    "000000012333333333333333333333333333333333333210000000000000000000000000",
    "000000123333333333333333333333333333333333333321000000000000000000000000",
    "000001233333333333333333333333333333333333333332100000000000000000000000",
    "000012333333333333333333333333333333333333333333210000000000000000000000",
    "000123333333333333333333333333333333333333333333321000000000000000000000",
    "001233333333333333333333333333333333333333333333332100000000000000000000",
    "012333333333333333333333333333333333333333333333333210000000000000000000",
    "111111111111111111111111111111111111111111111111111111110000000000000000",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
]

# Police 5 x 7 pour les lettres de SPHINX
POLICE = {
    "S": [".###.", "#....", "#....", ".###.", "....#", "....#", "####."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
}

# Couleurs du texte
FOND_TEXTE = PALETTE_SPHINX[0]
DEGRADE_TEXTE = [
    PALETTE_SPHINX[3],
    PALETTE_SPHINX[2],
    PALETTE_SPHINX[1],
    (140, 80, 20),
]
COULEUR_BRUIT = (80, 50, 20)
SIGNES = "#@$%&*01"

VERSION_SIMPLE = """
   ####   #####   #   #  #   #  #   #  #   #
  #       #   #   #   #  ##  #  ##  #  #  # 
   ###    #####   #####  # # #  # # #  ###  
      #   #       #   #  #  ##  #  ##  #  # 
  ####    #       #   #  #   #  #   #  #   #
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


def afficher_sphinx() -> None:
  """Dessine le sphinx ligne par ligne avec un effet de balayage."""
  largeur = len(SPHINX[0])
  for y in range(0, len(SPHINX), 2):
    haut = SPHINX[y]
    bas = SPHINX[y + 1]
    ligne = ""
    for x in range(largeur):
      ligne += (
          fg(PALETTE_SPHINX[int(haut[x])])
          + bg(PALETTE_SPHINX[int(bas[x])])
          + "▀"
      )
    print(ligne + RESET)
    time.sleep(0.03)


def ligne_vide(largeur: int) -> list:
  """Retourne une ligne de la grille sans aucune case pleine."""
  return [False] * largeur


def grille_texte(largeur: int) -> list:
  """Retourne la grille des cases pleines (True) de SPHINX, centrée."""
  res = [ligne_vide(largeur)]
  mot = "SPHINX"
  for rang in range(7):
    motif = ""
    for i in range(len(mot)):
      if i > 0:
        motif += "."
      motif += POLICE[mot[i]][rang]
    large = ""
    for c in motif:
      large += c * 3
    marge = (largeur - len(large)) // 2
    large = "." * marge + large
    ligne = []
    for x in range(largeur):
      ligne.append(x < len(large) and large[x] == "#")
    res.append(ligne)
  res.append(ligne_vide(largeur))
  return res


def image_texte(grille: list, signes: list, seuils: list, progression: float) -> list:
  """Construit une image du texte pour l'animation."""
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


def afficher_texte(largeur: int) -> None:
  """Fait apparaître SPHINX au milieu de caractères aléatoires."""
  grille = grille_texte(largeur)
  signes = []
  seuils = []
  for y in range(len(grille)):
    ligne_signes = []
    ligne_seuils = []
    for x in range(len(grille[y])):
      ligne_signes.append(random.choice(SIGNES))
      ligne_seuils.append(random.random())
    signes.append(ligne_signes)
    seuils.append(ligne_seuils)

  etapes = 20
  for etape in range(etapes + 1):
    lignes = image_texte(grille, signes, seuils, etape / etapes)
    if etape > 0:
      print(f"\033[{len(lignes)}A", end="")
    print("\n".join(lignes))
    time.sleep(0.06)


def ascii_sphinx() -> None:
  """Affiche l'écran SPHINX complet ou la version texte simple."""
  if couleurs_disponibles():
    print()
    afficher_sphinx()
    afficher_texte(len(SPHINX[0]))
    print()
  else:
    print(VERSION_SIMPLE)


if __name__ == "__main__":
    ascii_sphinx()
