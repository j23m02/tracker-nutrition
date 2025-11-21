import os
import json
from nutrition.tracker import Tracker
from nutrition.analyzer import Analyzer
from fitness.steps import Steps
from fitness.sleep import Sleep

# --- Chemins et Variables Globales ---

# Le fichier de configuration où les données utilisateur seront sauvegardées
CONFIG_FILE = "O:/Programmation_oriente_objet/tracker-nutrition/src/data/user_config.json"

# Variables globales par défaut (si aucun fichier n'existe)
DONNEES_UTILISATEUR_DEFAUT = {
    'poids': 70.0,
    'taille': 180,
    'age': 20
}
DONNEES_UTILISATEUR = {} # Sera rempli par charger_configuration

# --- Fonctions de Persistance ---

def charger_configuration(default_data):
    """Charge les données utilisateur depuis le fichier JSON."""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Erreur lors du chargement de la configuration: {e}. Utilisation des valeurs par défaut.")
            return default_data
    return default_data

def sauvegarder_configuration(data):
    """Sauvegarde les données utilisateur dans le fichier JSON."""
    try:
        # Crée le dossier 'data' si nécessaire
        os.makedirs(os.path.dirname(CONFIG_FILE), exist_ok=True) 
        with open(CONFIG_FILE, 'w') as f:
            json.dump(data, f, indent=4)
        print("Configuration utilisateur sauvegardée.")
    except Exception as e:
        print(f"Erreur lors de la sauvegarde de la configuration: {e}")

# --- Fonction de Configuration Utilisateur ---

def configurer_utilisateur():
    """Demande et stocke les informations de l'utilisateur."""
    global DONNEES_UTILISATEUR
    print("\n--- Configuration des données utilisateur ---")
    try:
        # Ligne 'or DONNEES_UTILISATEUR...' permet de laisser le champ vide pour conserver la valeur actuelle
        poids = float(input(f"Entrez votre poids en kg (actuel: {DONNEES_UTILISATEUR['poids']} kg): ") or DONNEES_UTILISATEUR['poids'])
        taille = int(input(f"Entrez votre taille en cm (actuelle: {DONNEES_UTILISATEUR['taille']} cm): ") or DONNEES_UTILISATEUR['taille'])
        age = int(input(f"Entrez votre âge (actuel: {DONNEES_UTILISATEUR['age']} ans): ") or DONNEES_UTILISATEUR['age'])
        
        # Mise à jour de la variable globale et sauvegarde
        DONNEES_UTILISATEUR['poids'] = poids
        DONNEES_UTILISATEUR['taille'] = taille
        DONNEES_UTILISATEUR['age'] = age
        
        sauvegarder_configuration(DONNEES_UTILISATEUR)
        
        return True
    except Exception:
        print("Erreur : Veuillez entrer des valeurs numériques valides.")
        return False

# --- Fonction Principale ---

def main():
    print("Bienvenue dans le tracker de nutrition et de fitness!")
    
    # CHARGEMENT DE LA CONFIGURATION AU DÉMARRAGE
    global DONNEES_UTILISATEUR
    DONNEES_UTILISATEUR = charger_configuration(DONNEES_UTILISATEUR_DEFAUT)
    print(f"Données utilisateur chargées: Poids={DONNEES_UTILISATEUR['poids']}kg, Taille={DONNEES_UTILISATEUR['taille']}cm, Âge={DONNEES_UTILISATEUR['age']} ans.")
    
    # Initialisation des classes avec les données utilisateur
    tracker = Tracker()
    analyzer = Analyzer(data_source="O:/Programmation_oriente_objet/tracker-nutrition/src/data/additives.txt")
    steps = Steps(poids=DONNEES_UTILISATEUR['poids']) 
    sleep = Sleep()

    while True:
        print("\nOptions:")
        print("1. Ajouter un aliment")
        print("2. Analyser les aliments")
        print("3. Enregistrer les pas")
        print("4. Enregistrer le sommeil")
        print("5. Quitter")
        print("6. Configurer mes données (Poids, Taille, Âge)")

        choix = input("Choisissez une option: ")

        if choix == '1':
            try:
                aliment = input("Entrez le nom de l'aliment: ")
                calories = float(input("Entrez les calories: "))
                proteines = float(input("Entrez les protéines: "))
                lipides = float(input("Entrez les lipides: "))
                glucides = float(input("Entrez les glucides: "))
            except ValueError:
                print("Erreur : Veuillez entrer des valeurs numériques valides pour les macros.")
                continue
            
            food_data = {
                'nom': aliment,
                'calories': calories,
                'proteins': proteines,
                'fats': lipides,
                'carbs': glucides,
            }
            tracker.ajouter_aliment(food_data)
            print("Aliment ajouté avec succès!")

        elif choix == '2':
            analyzer.analyser_aliments(tracker.get_aliments())
        
        elif choix == '3':
            try:
                nombre_de_pas = int(input("Entrez le nombre de pas: "))
            except ValueError:
                print("Erreur : Veuillez entrer un nombre entier pour les pas.")
                continue
            steps.enregistrer_pas(nombre_de_pas) 

        elif choix == '4':
            try:
                heures_de_sommeil = float(input("Entrez le nombre d'heures de sommeil: "))
            except ValueError:
                print("Erreur : Veuillez entrer une valeur numérique pour le sommeil.")
                continue
            sleep.enregistrer_sommeil(heures_de_sommeil)

        elif choix == '5':
            print("Merci d'avoir utilisé le tracker. À bientôt!")
            break
        
        elif choix == '6':
            if configurer_utilisateur():
                # Mise à jour de l'instance steps avec le nouveau poids enregistré
                steps.POIDS_KG = DONNEES_UTILISATEUR['poids']
                
        else:
            print("Option invalide, veuillez réessayer.")

if __name__ == "__main__":
    main()