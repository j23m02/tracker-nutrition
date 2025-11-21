# Fichier : src/fitness/steps.py

class Steps:
    # Le __init__ prend maintenant le poids en argument
    def __init__(self, poids=70.0): 
        self.steps_log = []
        self.POIDS_KG = poids  # Poids actuel de l'utilisateur
        self.CALORIES_PAR_PAS_BASE = 0.045  # Estimation Kcal/pas pour 70kg
        self.OBJECTIF_PAS = 10000

    def enregistrer_pas(self, nombre_de_pas):
        """Enregistre le nombre de pas et calcule les calories brûlées."""
        
        # 1. Calcul des calories basé sur le poids actuel
        calories_brulees = self.calculer_calories(nombre_de_pas)
        
        # 2. Enregistrement des données
        from datetime import datetime
        self.steps_log.append({
            'date': datetime.now().strftime("%Y-%m-%d"),
            'pas': nombre_de_pas,
            'calories_brulees': calories_brulees
        })
        
        # 3. Affichage du résultat
        print(f"Pas enregistrés : {nombre_de_pas}. Calories brûlées estimées : {round(calories_brulees)} Kcal.")
        if nombre_de_pas >= self.OBJECTIF_PAS:
            print("Objectif de 10 000 pas atteint ! Excellent pour ta santé.")
        else:
            print(f"Encore {self.OBJECTIF_PAS - nombre_de_pas} pas pour atteindre ton objectif.")


    def calculer_calories(self, nombre_de_pas):
        """
        Estime les calories en fonction des pas et du poids de l'utilisateur.
        """
        # Formule ajustant la base (0.045 Kcal/pas) par le ratio du poids
        facteur_ajustement = self.POIDS_KG / 70.0  
        taux_kcal = self.CALORIES_PAR_PAS_BASE * facteur_ajustement
        
        return nombre_de_pas * taux_kcal
        
    def get_log(self):
        """Retourne le journal des pas."""
        return self.steps_log