import math
import unittest
from calc_engine import CalculationError, calculate


class CalculatorTests(unittest.TestCase):
    def test_basic_arithmetic_and_precedence(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)
        self.assertEqual(calculate("(2 + 3) * 4"), 20)
        self.assertEqual(calculate("2^3"), 8)

    def test_scientific_functions_degrees(self):
        self.assertAlmostEqual(calculate("sin(30)"), 0.5)
        self.assertEqual(calculate("sqrt(81)"), 9)
        self.assertEqual(calculate("log(1000)"), 3)
        self.assertAlmostEqual(calculate("ln(e)"), 1)

    def test_constants_percent_and_factorial(self):
        self.assertAlmostEqual(calculate("pi"), math.pi)
        self.assertEqual(calculate("50/100"), 0.5)
        self.assertEqual(calculate("fact(5)"), 120)

    def test_rejects_python_execution_and_bad_domain(self):
        for expression in ("__import__('os')", "sqrt(-1)", "1/0", "fact(-1)"):
            with self.subTest(expression=expression), self.assertRaises(CalculationError):
                calculate(expression)


if __name__ == "__main__":
    unittest.main()
