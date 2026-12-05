import copy
import unittest
from fractions import Fraction
from itertools import combinations
from math import gcd

from src.exact import lonely_intervals, valid_time, witness
from src.bounded import candidates, generate
from scripts.verify_certificate import verify


class ExactTests(unittest.TestCase):
    def test_tight_twenty(self):
        intervals = lonely_intervals(range(1, 20), 20)
        expected = [(Fraction(a, 20), Fraction(a, 20))
                    for a in range(1, 20) if gcd(a, 20) == 1]
        self.assertEqual(intervals, expected)

    def test_normalization_and_duplicates(self):
        self.assertEqual(witness([100, 200], 3), Fraction(1, 300))
        self.assertTrue(valid_time([100, 200], 3, Fraction(1, 300)))
        self.assertEqual(witness([1, 1, 2], 3), Fraction(1, 3))

    def test_empty_above_true_threshold(self):
        self.assertEqual(lonely_intervals([1, 2], 2), [])
        self.assertIsNone(witness([1, 2], 2))

    def test_boundary(self):
        self.assertTrue(valid_time([1], 20, Fraction(1, 20)))
        self.assertFalse(valid_time([1], 20, Fraction(1, 21)))

    def test_dyadic_obstruction_and_level20(self):
        speeds = range(1, 20)
        for level in [1, 2, 4, 8, 16]:
            self.assertFalse(any(valid_time(speeds, 20, Fraction(a, level*23))
                                 for a in range(level*23)))
        times = [Fraction(a, 460) for a in range(460)
                 if valid_time(speeds, 20, Fraction(a, 460))]
        self.assertEqual(times, [Fraction(a, 20) for a in range(1, 20) if gcd(a, 20) == 1])

    def test_crosscheck_complete_algorithms(self):
        # Vary thresholds, including false instances, so this is more than
        # checking known positive conjecture cases.
        for n in range(2, 7):
            points = candidates(8, n)
            for k in range(1, 5):
                for speeds in combinations(range(1, 9), k):
                    by_endpoints = next((t for t in points if valid_time(speeds, n, t)), None)
                    intervals = lonely_intervals(speeds, n)
                    self.assertEqual(by_endpoints, intervals[0][0] if intervals else None)

    def test_certificate_and_corruption(self):
        cert = generate(8, 3, 4)
        self.assertEqual(verify(cert)["checked_cases"], 56)
        broken = copy.deepcopy(cert)
        broken["witnesses"] = ["1/10000"]
        with self.assertRaises(ValueError):
            verify(broken)
        broken = copy.deepcopy(cert)
        broken["expected_cases"] -= 1
        with self.assertRaises(ValueError):
            verify(broken)
        broken = copy.deepcopy(cert)
        broken["assignment_sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            verify(broken)

    def test_input_validation(self):
        for speeds, n in [([], 20), ([0, 1], 20), ([-1, 2], 20), ([1.0], 20), ([1], 1)]:
            with self.assertRaises(ValueError):
                witness(speeds, n)


if __name__ == "__main__":
    unittest.main()
