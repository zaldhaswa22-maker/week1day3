
import unittest
import numpy as np

class TestData(unittest.TestCase):

    def test_average(self):
        self.assertEqual(np.mean([80, 70, 90]), 80)

    def test_total(self):
        self.assertEqual(sum([80, 70, 90]), 240)

    def test_length(self):
        self.assertEqual(len([80, 70, 90]), 3)

if __name__ == "__main__":
    unittest.main()
