"""Jour 4 : jeu La Juste Conso en console (pages 14-17 du sujet)."""

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"


def train_ai(path="cars.csv"):
    cars = pd.read_csv(path)
    X = cars[VARIABLES]
    y = cars[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    modele = LinearRegression()
    modele.fit(X_train, y_train)
    test = cars.loc[X_test.index]
    return modele, test


def read_propositions(text):
    try:
        valeur = float(text.replace(",", "."))
        if valeur > 0 and valeur != float("inf") and valeur != float("-inf") and valeur == valeur:
            return valeur
    except (ValueError, AttributeError):
        pass
    return None


def compare(proposition_player, proposition_ai, real_value):
    erreur_player = abs(proposition_player - real_value)
    erreur_ai = abs(proposition_ai - real_value)
    if erreur_player < erreur_ai:
        return "player"
    if erreur_ai < erreur_player:
        return "ai"
    return "draw"


def play_game(modele, test, nb_rounds=5):
    cars = test.sample(nb_rounds)
    score_player = 0
    score_ai = 0
    erreurs_player = []
    erreurs_ai = []

    for numero, (_, car) in enumerate(cars.iterrows(), start=1):
        print(f"Manche {numero} : {car['name']} ({int(car['year'])}) - "
              f"{car['weight']} kg, {car['horsepower']} ch, {car['cylinders']} cm3")
        proposition_player = None
        while proposition_player is None:
            texte = input("Votre estimation (L/100 km) : ")
            proposition_player = read_propositions(texte)
            if proposition_player is None:
                print("Entrez un nombre strictement positif.")

        ligne = pd.DataFrame([car[VARIABLES]])
        proposition_ai = float(modele.predict(ligne)[0])
        real_value = float(car[TARGET])
        gagnant = compare(proposition_player, proposition_ai, real_value)

        erreurs_player.append(abs(proposition_player - real_value))
        erreurs_ai.append(abs(proposition_ai - real_value))

        if gagnant == "player":
            score_player += 1
        elif gagnant == "ai":
            score_ai += 1

        print(f"Vraie conso : {real_value:.1f} | Vous : {proposition_player:.1f} | "
              f"IA : {proposition_ai:.1f} -> gagnant : {gagnant}")
        print(f"Score : vous {score_player} - {score_ai} IA")

    print("Partie terminée !")
    print(f"Votre erreur moyenne : {sum(erreurs_player) / len(erreurs_player):.2f} L/100 km")
    print(f"Erreur moyenne de l'IA : {sum(erreurs_ai) / len(erreurs_ai):.2f} L/100 km")


if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)
