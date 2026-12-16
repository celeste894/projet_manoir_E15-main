# Documentation du Graphe et des Tests — Manoir E15 (45 pages)

## 1. Lancement du jeu
Depuis le dossier racine contenant `moteur.py` :
```bash
python moteur.py histoire_E15
```

## 2. Table complète des transitions (pour le graphe)
- `menu()` -> `page1`
- `page1` -> `page45` (choix 1 : rester chez soi) | `page2` (choix 2 : entrer dans la forêt)
- `page2` -> `page3` (fouiller le vestibule) | `page4` (aller au centre du hall)
- `page3` -> `page4` (récupère ou non la `lampe torche`)
- `page4` -> `page5` (affiche le plan 3x3 du manoir)
- `page5` (Grand Hall) -> `page6` (Aile Ouest) | `page17` (Aile Est) | `page29` (Étage) | `page40` (Portail Final)
- **Aile Ouest (Pages 6 à 16) :**
  - `page6` -> `page5` (si déjà faite) | `page7` | `-1` (si pas de lampe et PV <= 0)
  - `page7` -> `page8` (leviers 1, 2 ou 3) | `-1` (si PV <= 0)
  - `page8` -> `page9` (Sphinx) | `page10` (tunnel étroit)
  - `page9` -> `page11` (énigme `109` réussie) | `page10` (échec 3 essais) | `-1` (si PV <= 0)
  - `page10` -> `page12` | `-1` (si PV <= 0)
  - `page11` -> `page12` (+2 PV)
  - `page12` -> `page13` (combattre) | `page14` (fuir)
  - `page13` -> `page15` (victoire combat) | `-1` (défaite)
  - `page14` -> `page15` (-3 PV) | `-1` (si PV <= 0)
  - `page15` -> `page16` (obtient `Clé de Fer` + `chiffre_1 = "1"`)
  - `page16` -> `page5`
- **Aile Est (Pages 17 à 28) :**
  - `page17` -> `page5` (si déjà faite) | `page18`
  - `page18` -> `page19` (faire équipe avec Laura) | `page20` (refuser)
  - `page19` -> `page21` (-3 PV) | `-1` (si PV <= 0)
  - `page20` -> `page21` (obtient `ail` + 1 PV)
  - `page21` -> `page22` (muffin rouge) | `page23` (muffin bleu) | `page24` (aucun)
  - `page22` -> `page24` (taille `geante` ou retour `normale`)
  - `page23` -> `page25` (taille `minuscule`) | `page24` (retour `normale`)
  - `page24` -> `page27` (si géant, minuscule ou matraque) | `page26` (cellier) | `-1` (si PV <= 0)
  - `page25` -> `page27` (conduit d'aération)
  - `page26` -> `page27` (ail ou victoire combat vampire) | `-1` (défaite)
  - `page27` -> `page28` (obtient `Clé d'Argent` + `chiffre_2 = "0"`)
  - `page28` -> `page5`
- **Étage (Pages 29 à 39) :**
  - `page29` -> `page5` (si déjà faite) | `page30`
  - `page30` -> `page31` (question booléenne) | `-1` (si PV <= 0)
  - `page31` -> `page32` (rayon Informatique) | `page33` (rayon Bestiaire)
  - `page32` -> `page34` (obtient `notes de Turing`)
  - `page33` -> `page34` (+2 Force, +2 PV)
  - `page34` -> `page35`
  - `page35` -> `page36`
  - `page36` -> `page37` (matrice 3x3 Turing) | `page36` (réessayer) | `-1` (si PV <= 0)
  - `page37` -> `page38`
  - `page38` -> `page39` (victoire Dragon) | `-1` (défaite)
  - `page39` -> `page5` (obtient `Clé d'Or` + `chiffre_3 = "9"`)
- **Portail Final & Fins (Pages 40 à 45) :**
  - `page40` -> `page41` (si 3 clés, Dragon vaincu et Turing résolu) | `page42` (si 3 clés sans ces deux conditions) | `page44` (si géant) | `page5` (si clés manquantes)
  - `page41` -> `page42` (Fin 1) | `page43` (Fin 2 : Dragon + Turing) | `page44` (Fin 3 : Géant) | `-1` (3 erreurs de code)
  - `page42` -> `0`
  - `page43` -> `0`
  - `page44` -> `0`
  - `page45` -> `0`

## 3. Exemples de chemins de test à reporter sur la fiche d'évaluation
- **Chemin 1 (Fin 4 — Épilogue prudent) :**
  `menu : « Arthur », « 1 » >> 1 : « 1 » >> 45 (Fin 0)`
- **Chemin 2 (Fin 3 — Géant) :**
  `menu : « Arthur », « 1 » >> 1 : « 2 », « 1 » >> 2 : « 2 » >> 4 : « 1 » >> 5 : « 2 » >> 17 >> 18 : « 2 » >> 20 >> 21 : « 1 » >> 22 : « 1 » >> 24 >> 27 : « 1 » >> 28 >> 5 : « 4 » >> 40 : « 1 » >> 44 (Fin 0)`
- **Chemin 3 (Fin 2 — Héros complet avec les 3 clés) :**
  `menu : « Arthur », « 1 » >> 1 : « 2 », « 2 » >> 2 : « 1 » >> 3 : « 1 » >> 4 : « 1 » >> 5 : « 1 » >> 6 >> 7 : « 2 » >> 8 : « 1 » >> 9 : « 109 » >> 11 >> 12 : « 1 » >> 13 : « 1, 1, 1, 1 » >> 15 : « 1 » >> 16 >> 5 : « 2 » >> 17 >> 18 : « 2 » >> 20 >> 21 : « 2 » >> 23 : « 1 » >> 25 >> 27 : « 1 » >> 28 >> 5 : « 3 » >> 29 >> 30 : « 1 » >> 31 : « 1 » >> 32 >> 34 : « 1 » >> 35 : « 1 » >> 36 : « 2, 2, 2, 3 » >> 37 : « 1 » >> 38 : « 1, 1, 1, 1, 1, 1 » >> 39 : « 1 » >> 5 : « 4 » >> 40 >> 41 : « 666 » >> 43 (Fin 0)`
