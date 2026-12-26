
#import os

import sys
from pathlib import Path
src_path = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(src_path))

#print("Current Filder: ", os.getcwd())
#print("Files: ", os.listdir())



import unittest

from ride_advisor.utils.ride import calculate_fare, get_traffic_multiplier

class FareTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(calculate_fare(15, "economy"), 230)

    def test_traffic(self):
        for level, factor in zip(["low", "medium", "high"], [1, 1.2, 1.5]):
            self.assertEqual(get_traffic_multiplier(level), factor)

    def test_total(self):
        for km, level, ride, total in [(15,"high","economy",345),
                                       (100,"medium","comfort",1890),
                                       (5,"low","premium",200)]:
            with self.subTest(ride=ride):
                self.assertAlmostEqual(calculate_fare(km, ride) * get_traffic_multiplier(level), total)
    
if __name__ == "__main__":
    unittest.main() 