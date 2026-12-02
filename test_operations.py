"""
test_operations.py - automatic tests for operations.py

Please DON'T edit this file to make your code "pass" - fix operations.py instead!

Run everything with:      python check.py
Or the raw unittest way:  python -m unittest -v
"""

import unittest

import operations as ops


class TestAdd(unittest.TestCase):
    def test_whole_numbers(self):
        self.assertEqual(ops.add(2, 3), 5)

    def test_negatives(self):
        self.assertEqual(ops.add(-1, 1), 0)
        self.assertEqual(ops.add(-4, -6), -10)

    def test_decimals(self):
        self.assertAlmostEqual(ops.add(0.1, 0.2), 0.3)


class TestSubtract(unittest.TestCase):
    def test_whole_numbers(self):
        self.assertEqual(ops.subtract(10, 4), 6)

    def test_result_below_zero(self):
        self.assertEqual(ops.subtract(4, 10), -6)

    def test_decimals(self):
        self.assertAlmostEqual(ops.subtract(5.5, 0.5), 5.0)


class TestMultiply(unittest.TestCase):
    def test_whole_numbers(self):
        self.assertEqual(ops.multiply(3, 4), 12)

    def test_negatives(self):
        self.assertEqual(ops.multiply(-2, 5), -10)
        self.assertEqual(ops.multiply(-2, -5), 10)

    def test_zero(self):
        self.assertEqual(ops.multiply(7, 0), 0)


class TestDivide(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(ops.divide(10, 2), 5)

    def test_decimal_answer(self):
        self.assertAlmostEqual(ops.divide(7, 2), 3.5)

    def test_negative(self):
        self.assertEqual(ops.divide(-9, 3), -3)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            ops.divide(5, 0)


class TestSquare(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(ops.square(4), 16)

    def test_negative(self):
        self.assertEqual(ops.square(-3), 9)

    def test_zero(self):
        self.assertEqual(ops.square(0), 0)

    def test_decimal(self):
        self.assertAlmostEqual(ops.square(1.5), 2.25)


class TestPower(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(ops.power(2, 3), 8)
        self.assertEqual(ops.power(10, 2), 100)

    def test_power_of_zero_is_one(self):
        self.assertEqual(ops.power(5, 0), 1)

    def test_negative_base(self):
        self.assertEqual(ops.power(-2, 3), -8)

    def test_decimal_base(self):
        self.assertAlmostEqual(ops.power(1.5, 2), 2.25)


class TestFactorial(unittest.TestCase):
    def test_small_numbers(self):
        self.assertEqual(ops.factorial(1), 1)
        self.assertEqual(ops.factorial(5), 120)

    def test_zero_factorial_is_one(self):
        self.assertEqual(ops.factorial(0), 1)

    def test_bigger_number(self):
        self.assertEqual(ops.factorial(10), 3628800)

    def test_negative_raises_value_error(self):
        with self.assertRaises(ValueError):
            ops.factorial(-2)


class TestRandomNumber(unittest.TestCase):
    def test_returns_whole_number(self):
        self.assertIsInstance(ops.random_number(1, 6), int)

    def test_stays_in_range(self):
        for _ in range(500):
            self.assertTrue(1 <= ops.random_number(1, 6) <= 6)

    def test_includes_both_ends(self):
        rolls = {ops.random_number(1, 6) for _ in range(500)}
        self.assertEqual(rolls, {1, 2, 3, 4, 5, 6},
                         "Over 500 rolls of 1-6 every number should appear at least once")

    def test_same_low_and_high(self):
        self.assertEqual(ops.random_number(5, 5), 5)


class TestModulo(unittest.TestCase):
    def test_remainder(self):
        self.assertEqual(ops.modulo(10, 3), 1)
        self.assertEqual(ops.modulo(17, 5), 2)

    def test_no_remainder(self):
        self.assertEqual(ops.modulo(9, 3), 0)

    def test_modulo_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            ops.modulo(5, 0)


class TestNegate(unittest.TestCase):
    def test_positive_becomes_negative(self):
        self.assertEqual(ops.negate(5), -5)

    def test_negative_becomes_positive(self):
        self.assertEqual(ops.negate(-3), 3)

    def test_zero(self):
        self.assertEqual(ops.negate(0), 0)


class TestPercentage(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(ops.percentage(25, 200), 12.5)
        self.assertAlmostEqual(ops.percentage(1, 4), 25)

    def test_whole(self):
        self.assertAlmostEqual(ops.percentage(50, 50), 100)

    def test_whole_of_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            ops.percentage(5, 0)


class TestAbsolute(unittest.TestCase):
    def test_negative(self):
        self.assertEqual(ops.absolute(-7), 7)
        self.assertAlmostEqual(ops.absolute(-2.5), 2.5)

    def test_positive_unchanged(self):
        self.assertEqual(ops.absolute(7), 7)

    def test_zero(self):
        self.assertEqual(ops.absolute(0), 0)


class TestCube(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(ops.cube(3), 27)

    def test_negative(self):
        self.assertEqual(ops.cube(-2), -8)

    def test_zero(self):
        self.assertEqual(ops.cube(0), 0)

    def test_decimal(self):
        self.assertAlmostEqual(ops.cube(1.5), 3.375)


if __name__ == "__main__":
    unittest.main(verbosity=2)
