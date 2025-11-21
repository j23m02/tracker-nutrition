# README.md

# Tracker de Nutrition et d'Objectifs de Pas et de Sommeil

Ce projet est un tracker de nutrition et un analyseur d'objectifs de pas et de sommeil. Il permet aux utilisateurs de suivre leur apport nutritionnel, de surveiller leur activité physique et d'analyser leurs habitudes de sommeil.

## Structure du Projet

- **src/main.py** : Point d'entrée de l'application, gère l'interaction avec l'utilisateur.
- **src/nutrition/tracker.py** : Classe `Tracker` pour saisir et analyser les aliments consommés.
- **src/nutrition/analyzer.py** : Classe `Analyzer` pour analyser les données nutritionnelles et signaler les additifs.
- **src/fitness/steps.py** : Classe `Steps` pour suivre le nombre de pas quotidiens.
- **src/fitness/sleep.py** : Classe `Sleep` pour suivre les heures de sommeil.
- **src/utils/helpers.py** : Fonctions utilitaires pour la manipulation de fichiers et des calculs.

## Installation

1. Clonez le dépôt :
   ```
   git clone <URL_DU_DEPOT>
   ```
2. Accédez au répertoire du projet :
   ```
   cd tracker-nutrition
   ```
3. Installez les dépendances :
   ```
   pip install -r requirements.txt
   ```

## Utilisation

Pour exécuter le programme, utilisez la commande suivante :
```
python src/main.py
```

## Tests

Des tests unitaires sont fournis pour vérifier le bon fonctionnement des modules. Pour exécuter les tests, utilisez :
```
pytest tests/
```

## Contribuer

Les contributions sont les bienvenues ! Veuillez soumettre une demande de tirage pour toute amélioration ou correction de bogue.

## License

Ce projet est sous licence MIT.