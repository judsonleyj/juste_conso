# La Juste Conso contre l’IA

## Lancer le jeu

Installer les bibliothèques prévues par le sujet : `pip install pandas matplotlib scikit-learn`.
Garder `cars.csv` à côté de `game.py`, puis lancer `python game.py` dans le terminal.
Le jeu propose cinq voitures à estimer ; le joueur et l’IA marquent selon la précision de leurs réponses.

## En cinq lignes : ce que nous avons compris de l’IA

1. Une IA peut apprendre à estimer une valeur à partir d’exemples.
2. Ici, elle prédit une consommation avec le poids, la puissance et la cylindrée.
3. L’entraînement permet de calculer les paramètres de sa formule.
4. On évalue ses prédictions sur des voitures non vues pendant l’entraînement.
5. Sa qualité se mesure en comparant son erreur à une référence simple, et les voitures anciennes limitent son usage.

## Source des données

Auto MPG, UCI Machine Learning Repository, licence CC BY 4.0 (selon le sujet). Le fichier `cars.csv` est la version adaptée pour l’exercice : 392 voitures, six colonnes et unités métriques.
