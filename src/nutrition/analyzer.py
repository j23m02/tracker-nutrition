# Fichier : src/nutrition/analyzer.py

class Analyzer: # <<< VÉRIFIEZ BIEN LE 'A' MAJUSCULE ICI !
    def __init__(self, data_source):
        self.data_source = data_source
        self.additives = self.load_additives()

    def load_additives(self):
        # Charge les additifs depuis un fichier (gestion de la FileNotFoundError)
        additives = {}
        try:
            with open(self.data_source, 'r') as file:
                for line in file:
                    parts = line.strip().split(',')
                    if len(parts) == 2:
                        item, additive = parts
                        additives[item.strip().lower()] = additive.strip()
        except FileNotFoundError:
            # Important : Le message d'erreur indique le chemin exact si le fichier est manquant
            print(f"ATTENTION : Fichier d'additifs non trouvé à {self.data_source}. L'analyse sera limitée.")
        except Exception as e:
            print(f"Erreur lors de la lecture du fichier d'additifs : {e}")
        return additives

    def analyze_food(self, food_item_name):
        """Vérifie un seul nom d'aliment par rapport à la liste d'additifs."""
        food_item_name_lower = food_item_name.lower()
        
        if food_item_name_lower in self.additives:
            return f"{food_item_name} contient un additif: {self.additives[food_item_name_lower]}"
        else:
            return f"{food_item_name} ne contient pas d'additifs connus."

    def analyser_aliments(self, liste_aliments):
        """Prend la liste des aliments du tracker et effectue l'analyse globale."""
        print("\n--- Analyse des Additifs et Perturbateurs ---")
        
        if not liste_aliments:
            print("Le journal alimentaire est vide pour l'analyse.")
            return

        for aliment in liste_aliments:
            nom_aliment = aliment.get('nom', 'Aliment inconnu')
            
            # 1. Analyse des additifs
            resultat_additif = self.analyze_food(nom_aliment)
            print(f"- {resultat_additif}")
            
            # 2. Analyse des perturbateurs endocriniens (méthode vide pour l'instant)
            self.report_endocrine_disruptors(aliment)

        print("--- Analyse terminée ---")

    def report_endocrine_disruptors(self, food_data):
        # Logique pour signaler les perturbateurs endocriniens (Phytoestrogènes)
        if "soja" in food_data.get('nom', '').lower() or "lin" in food_data.get('nom', '').lower():
             print(f"  [⚠️ Alerte] {food_data['nom']} peut contenir des phytoestrogènes/perturbateurs.")
        pass