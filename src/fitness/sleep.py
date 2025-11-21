class Sleep:
    def __init__(self):
        self.sleep_data = []
        self.objectif_sommeil = 8 # Ajout de l'objectif pour la personnalisation

    # MÉTHODE RENOMMÉE POUR CORRESPONDRE À L'APPEL DANS main.py
    def enregistrer_sommeil(self, hours):
        """Enregistre les heures de sommeil."""
        
        # Ajout de la date et de l'objectif pour rendre les données plus utiles
        from datetime import datetime 
        self.sleep_data.append({
            'date': datetime.now().strftime("%Y-%m-%d"),
            'heures': hours
        })
        
        # Petit feedback immédiat
        if hours < self.objectif_sommeil:
            print(f"Rappel : Votre objectif est de {self.objectif_sommeil} heures.")
        
    def visualize_progression(self):
        # Code pour visualiser la progression du sommeil
        pass

    def calculate_statistics(self):
        if not self.sleep_data:
            return {"average": 0, "total": 0, "nights": 0}
        
        # Utiliser les heures enregistrées dans le dictionnaire
        hours_list = [entry['heures'] for entry in self.sleep_data]
        
        total_sleep = sum(hours_list)
        average_sleep = total_sleep / len(hours_list)
        return {
            "average": average_sleep,
            "total": total_sleep,
            "nights": len(hours_list)
        }