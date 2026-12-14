"""
Fonctions utilitaires pour sécuriser les saisies de l'utilisateur.
Permet d'éviter toute erreur de saisie ou valeur imprévue dans les pages.
"""


def demander_choix(options_valides: list) -> str:
    """
    Demande une saisie au clavier tant que la réponse n'appartient pas
    à la liste options_valides.

    Paramètre :
        options_valides (list) : liste des chaînes acceptées (ex: ["1", "2"]).
    Retour :
        res (str) : le choix validé saisi par le joueur.
    """
    # Lecture initiale de la saisie utilisateur sans espaces superflus
    res: str = input("> ").strip()

    # Boucle tant que la saisie n'est pas dans les options autorisées
    while res not in options_valides:
        print(f"Choix invalide. Options possibles : {options_valides}")
        res = input("> ").strip()

    return res


def demander_entier_borne(message: str, minimum: int, maximum: int) -> int:
    """
    Demande un nombre entier compris entre minimum et maximum inclus.
    Vérifie d'abord que la chaîne saisie ne contient que des chiffres.

    Paramètres :
        message (str) : texte affiché avant la saisie.
        minimum (int) : borne inférieure autorisée.
        maximum (int) : borne supérieure autorisée.
    Retour :
        res (int) : entier valide compris dans l'intervalle [minimum, maximum].
    """
    res: int = minimum - 1
    saisie_valide: bool = False

    # La boucle continue tant qu'un entier dans les bornes n'a pas été saisi
    while not saisie_valide:
        texte: str = input(message).strip()
        # Vérification que la saisie est uniquement composée de chiffres
        if texte.isdigit():
            valeur: int = int(texte)
            if minimum <= valeur and valeur <= maximum:
                res = valeur
                saisie_valide = True
            else:
                print(f"Veuillez entrer un nombre entre {minimum} et {maximum}.")
        else:
            print("Saisie invalide : veuillez entrer un nombre entier.")

    return res
