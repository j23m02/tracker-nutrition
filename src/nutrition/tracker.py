import matplotlib.pyplot as plt
from datetime import datetime
import json
import os

class Tracker:
    """
    Gère le journal alimentaire, les objectifs nutritionnels et la visualisation 
    des macronutriments consommés.
    """
    def __init__(self):
        # Objectifs basés sur une prise de masse pour 70kg (ex: 2g/kg Prot)
        self.goals = {
            'calories': 3000,
            'proteins': 140, # grammes
            'fats': 70,      # grammes
            'carbs': 350     # grammes
        }
        self.food_log = []

    def ajouter_aliment(self, food_data):
        """Ajoute un aliment au journal avec un horodatage."""
        # Assure que les clés existent même si non fournies
        default_data = {
            'nom': 'Inconnu', 'calories': 0.0, 
            'proteins': 0.0, 'fats': 0.0, 'carbs': 0.0
        }
        
        # Fusionne les données par défaut avec les données fournies
        food_entry = {**default_data, **food_data}
        food_entry['date'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        self.food_log.append(food_entry)
        print(f"'{food_entry['nom']}' ajouté au journal.")

    def calculate_totals(self):
        """Calcule les totaux des macros et calories consommées."""
        totals = {
            'calories': 0.0,
            'proteins': 0.0,
            'fats': 0.0,
            'carbs': 0.0
        }
        for food in self.food_log:
            totals['calories'] += food.get('calories', 0)
            totals['proteins'] += food.get('proteins', 0)
            totals['fats'] += food.get('fats', 0)
            totals['carbs'] += food.get('carbs', 0)
        return totals

    def get_aliments(self):
        """Retourne le journal alimentaire complet."""
        return self.food_log

    def visualiser_macros(self):
        """Affiche les macros consommées comparées aux objectifs sous forme de graphique à barres."""
        if not self.food_log:
            print("Le journal alimentaire est vide. Veuillez d'abord ajouter des aliments.")
            return

        totals = self.calculate_totals()
        goals = self.goals
        
        # Préparation des données pour le graphique (Prot, Lip, Gluc)
        macros_labels_keys = ['proteins', 'fats', 'carbs']
        macros_labels_display = ['Protéines', 'Lipides', 'Glucides']
        
        current_values = [totals[m] for m in macros_labels_keys]
        goal_values = [goals[m] for m in macros_labels_keys]
        
        x = range(len(macros_labels_keys))
        width = 0.35  # Largeur des barres

        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Barres des valeurs actuelles
        rects1 = ax.bar([i - width/2 for i in x], current_values, width, label='Consommé (g)', color='skyblue')
        # Barres des objectifs
        rects2 = ax.bar([i + width/2 for i in x], goal_values, width, label='Objectif (g)', color='orange', alpha=0.6)
        
        ax.set_ylabel('Quantité (grammes)')
        ax.set_title('Suivi des Macro-Nutriments (Objectif Prise de Masse)')
        ax.set_xticks(x)
        ax.set_xticklabels(macros_labels_display)
        ax.legend()
        
        # Fonction pour ajouter les valeurs (quantités) au-dessus des barres
        def autolabel(rects):
            for rect in rects:
                height = rect.get_height()
                ax.annotate(f'{int(height)}g',
                            xy=(rect.get_x() + rect.get_width() / 2, height),
                            xytext=(0, 3),  # 3 points de décalage vertical
                            textcoords="offset points",
                            ha='center', va='bottom',
                            fontsize=9)

        autolabel(rects1) # Affiche la quantité consommée
        
        plt.show()