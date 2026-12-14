import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from calc import safe_divide  # noqa: E402


class SafeDivideTest(unittest.TestCase):
    def test_divides_integers_exactly(self):
        self.assertEqual(safe_divide(6, 3), 2.0)
        self.assertIsInstance(safe_divide(6, 3), float)

    def test_divides_integers_with_fraction(self):
        self.assertEqual(safe_divide(1, 2), 0.5)

    def test_returns_none_when_divisor_is_zero_int(self):
        self.assertIsNone(safe_divide(1, 0))

    def test_returns_none_when_divisor_is_zero_float(self):
        self.assertIsNone(safe_divide(1, 0.0))

    def test_zero_dividend_gives_zero_not_none(self):
        result = safe_divide(0, 5)
        self.assertIsNotNone(result)
        self.assertEqual(result, 0.0)

    def test_zero_divided_by_zero_returns_none(self):
        self.assertIsNone(safe_divide(0, 0))

    def test_negative_numbers(self):
        self.assertEqual(safe_divide(-6, 3), -2.0)
        self.assertEqual(safe_divide(6, -3), -2.0)
        self.assertEqual(safe_divide(-6, -3), 2.0)

    def test_divides_floats(self):
        self.assertEqual(safe_divide(7.5, 2.5), 3.0)


if __name__ == "__main__":
    unittest.main()
