import unittest
from src.fitness.steps import Steps
from src.fitness.sleep import Sleep

class TestFitness(unittest.TestCase):

    def setUp(self):
        self.steps_tracker = Steps()
        self.sleep_tracker = Sleep()

    def test_add_steps(self):
        self.steps_tracker.add_steps(1000)
        self.assertEqual(self.steps_tracker.get_total_steps(), 1000)

    def test_visualize_steps_progression(self):
        self.steps_tracker.add_steps(2000)
        self.steps_tracker.add_steps(3000)
        progression = self.steps_tracker.visualize_progression()
        self.assertIn(2000, progression)
        self.assertIn(3000, progression)

    def test_calculate_steps_statistics(self):
        self.steps_tracker.add_steps(1500)
        self.steps_tracker.add_steps(2500)
        stats = self.steps_tracker.calculate_statistics()
        self.assertEqual(stats['average'], 2000)

    def test_record_sleep(self):
        self.sleep_tracker.record_sleep(7)
        self.assertEqual(self.sleep_tracker.get_total_sleep(), 7)

    def test_visualize_sleep_progression(self):
        self.sleep_tracker.record_sleep(6)
        self.sleep_tracker.record_sleep(8)
        progression = self.sleep_tracker.visualize_progression()
        self.assertIn(6, progression)
        self.assertIn(8, progression)

    def test_calculate_sleep_statistics(self):
        self.sleep_tracker.record_sleep(5)
        self.sleep_tracker.record_sleep(9)
        stats = self.sleep_tracker.calculate_statistics()
        self.assertEqual(stats['average'], 7)

if __name__ == '__main__':
    unittest.main()