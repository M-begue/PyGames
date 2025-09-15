from typing import BinaryIO
import pickle
import os

fichier_binaire_morpion: str
fichier_binaire_morpion = "scores_morpion.bin" # Nom du fichier où sont stockés les scores

def charger_scores_morpion() -> list[tuple[str, int]]:
    #Charge les scores depuis le fichier binaire.
    fichier_score_morpion : BinaryIO
    scores : list[tuple[str, int]]

    scores = []

    if os.path.exists(fichier_binaire_morpion):
        with open(fichier_binaire_morpion, "rb") as fichier_score_morpion:
            scores = pickle.load(fichier_score_morpion)
        print("Chargement du fichier...")
        fichier_score_morpion.close()
    else:
        print("Fichier absent !")

    return scores # Liste des scores (chaque élément est un tuple : (gagnant, score))

def sauvegarder_scores_morpion(scores: list[tuple[str, int]]) -> None:
    #Sauvegarde la liste des scores dans le fichier binaire.
    fichier_score_morpion : BinaryIO
    fichier_binaire_morpion = "scores_morpion.bin"
    with open(fichier_binaire_morpion, "wb") as fichier_score_morpion:
        pickle.dump(scores, fichier_score_morpion)
    print("Sauvegarde du fichier...")
    fichier_score_morpion.close()

def ajouter_score_morpion(gagnant: str, scores : list[tuple[str, int]]) -> None:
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
    sauvegarder_scores_morpion(scores)


def afficher_scores_morpion() -> None:
    #Affiche les scores triés.
    scores = charger_scores_morpion()
    gagnant : str
    score : int

    gagnant = ""
    score = 0
    if not scores:
        print("\nAucun score disponible.")
    else:
        print("\n--- Classement des scores morpion ---")
        for i, (gagnant, score) in enumerate(scores, start=1): #Enumerate sert à parcourir une liste avec l'index (1, 2, 3, etc...) de chaque élément. Start sert à définir à partir de quel index commence le décompte
            print(f"{i}. {gagnant} : {score} points")
        print("--------------------------------------")
