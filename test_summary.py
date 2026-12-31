import unittest
from decimal import Decimal
from summary import totals


class SummaryTests(unittest.TestCase):
    def test_decimal(self):
        self.assertEqual(totals([{"amount": 0.1}, {"amount": 0.2}]), {"Other": Decimal("0.30")})

    def test_bad_values(self):
        for value in [0, -1, None, "NaN", "Infinity", "abc"]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                totals([{"amount": value}])
