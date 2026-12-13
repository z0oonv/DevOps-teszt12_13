import unittest
from app import osszeadas

class TestApp(unittest.TestCase):
    def test_osszeadas_pozitiv(self):
        # Ellenorzi, hogy 2 + 3 tenyleg 5-e
        self.assertEqual(osszeadas(2, 3), 5)

    def test_osszeadas_negativ(self):
        # Ellenorzi a negativ szamokat is
        self.assertEqual(osszeadas(-1, 1), 0)

if __name__ == '__main__':
    unittest.main()
    