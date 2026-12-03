"""Basic automated tests for the functions in this learning folder."""
import unittest

from functions import add, factorial
from practice_exercises import (
    calculate_cart_total,
    is_palindrome,
    is_valid_password,
)


class TestFunctions(unittest.TestCase):
    def test_factorial(self):
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)

    def test_factorial_rejects_negative_number(self):
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_factorial_rejects_non_integer(self):
        with self.assertRaises(ValueError):
            factorial(2.5)

    def test_add(self):
        self.assertEqual(add(10), 15)
        self.assertEqual(add(10, 2), 12)


class TestPracticeExercises(unittest.TestCase):
    def test_cart_total(self):
        cart = [{"name": "Pen", "price": 2, "quantity": 3}]
        self.assertEqual(calculate_cart_total(cart), 6)

    def test_palindrome(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(is_palindrome("Python"))

    def test_password_validation(self):
        self.assertTrue(is_valid_password("Password123!"))
        self.assertFalse(is_valid_password("short"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
