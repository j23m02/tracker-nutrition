import unittest
from src.nutrition.tracker import Tracker
from src.nutrition.analyzer import Analyzer

class TestTracker(unittest.TestCase):

    def setUp(self):
        self.tracker = Tracker()
        self.tracker.add_food("Pomme", calories=95, protein=0.5, fat=0.3, carbs=25)
        self.tracker.add_food("Poulet", calories=335, protein=25, fat=7, carbs=0)

    def test_add_food(self):
        self.assertEqual(len(self.tracker.food_log), 2)

    def test_calculate_totals(self):
        totals = self.tracker.calculate_totals()
        self.assertEqual(totals['calories'], 430)
        self.assertEqual(totals['protein'], 25.5)
        self.assertEqual(totals['fat'], 7.3)
        self.assertEqual(totals['carbs'], 25)

class TestAnalyzer(unittest.TestCase):

    def setUp(self):
        self.analyzer = Analyzer()

    def test_analyze_food(self):
        result = self.analyzer.analyze("Pomme")
        self.assertIn("additifs", result)  # Exemple de vérification

if __name__ == '__main__':
    unittest.main()