import unittest
from src.utils.helpers import some_utility_function  # Remplacez par la fonction réelle à tester

class TestHelpers(unittest.TestCase):

    def test_some_utility_function(self):
        # Testez le comportement attendu de la fonction utilitaire
        result = some_utility_function(args)  # Remplacez args par les arguments appropriés
        self.assertEqual(result, expected_result)  # Remplacez expected_result par le résultat attendu

if __name__ == '__main__':
    unittest.main()