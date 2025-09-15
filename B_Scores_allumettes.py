from typing import BinaryIO
import pickle
import os

fichier_binaire_allumettes: str
fichier_binaire_allumettes = "scores_allumettes.bin" # Nom du fichier où sont stockés les scores

def charger_scores_allumettes() -> list[tuple[str, int]]:
    #Charge les scores depuis le fichier binaire.
    fichier_score_allumettes : BinaryIO
    scores : list[tuple[str, int]]

    scores = []

    if os.path.exists(fichier_binaire_allumettes):
        with open(fichier_binaire_allumettes, "rb") as fichier_score_allumettes:
            scores = pickle.load(fichier_score_allumettes)
        print("Chargement du fichier...")
        fichier_score_allumettes.close()
    else:
        print("Fichier absent !")

    return scores # Liste des scores (chaque élément est un tuple : (gagnant, score))

def sauvegarder_scores_allumettes(scores: list[tuple[str, int]]) -> None:
    #Sauvegarde la liste des scores dans le fichier binaire.
    fichier_score_allumettes : BinaryIO
    fichier_binaire_allumettes = "scores_allumettes.bin"
    with open(fichier_binaire_allumettes, "wb") as fichier_score_allumettes:
        pickle.dump(scores, fichier_score_allumettes)
    print("Sauvegarde du fichier...")
    fichier_score_allumettes.close()

def ajouter_score_allumettes(gagnant: str, scores : list[tuple[str, int]]) -> None:
    #Ajoute un point au score du joueur s'il existe,sinon ajoute le joueur avec un score initial de 1.
    joueur_trouve: bool
    nouveau_score : int
    nouveau_joueur : tuple[str, int]
    position : int
    i : int

    i = 0
    joueur_trouve = False
    position = 0

    # Recherche du joueur dans la liste et mise à jour de son score
    for i in range(len(scores)):
        if scores[i][0] == gagnant: # Le joueur existe déjà
            joueur_trouve = True
            nouveau_score = scores[i][1] + 1
            scores[i] = (scores[i][0], nouveau_score) # Mise à jour du score

            # Tri manuel : déplacement vers la bonne position
            position = i
            while position > 0 and scores[position][1] > scores[position - 1][1]:
                scores[position], scores[position - 1] = scores[position - 1], scores[position]
                position = position - 1
            joueur_trouve = True
            i = len(scores)
            joueur_trouve = True

    # Si le joueur n'existe pas, on l'ajoute
    if not joueur_trouve:
        nouveau_joueur = (gagnant, 1)
        scores.append(nouveau_joueur) # Ajout du joueur

        # Tri manuel à l'insertion
        position = len(scores) - 1
        while position > 0 and scores[position][1] > scores[position - 1][1]:
            scores[position], scores[position - 1] = scores[position - 1], scores[position]
            position -= 1
    sauvegarder_scores_allumettes(scores)


def afficher_scores_allumettes() -> None:
    #Affiche les scores triés.
    scores = charger_scores_allumettes()
    gagnant : str
    score : int

    gagnant = ""
    score = 0
    if not scores:
        print("\nAucun score disponible.")
    else:
        print("\n--- Classement des scores Allumettes ---")
        for i, (gagnant, score) in enumerate(scores, start=1): #Enumerate sert à parcourir une liste avec l'index (1, 2, 3, etc...) de chaque élément. Start sert à définir à partir de quel index commence le décompte
            print(f"{i}. {gagnant} : {score} points")
        print("--------------------------------------")



