import unittest

from task_1 import caching_fibonacci


class TestCachingFibonacci(unittest.TestCase):
    def setUp(self):
        self.fib = caching_fibonacci()

    def test_fibonacci_base_cases(self):
        self.assertEqual(self.fib(0), 0)
        self.assertEqual(self.fib(1), 1)

    def test_fibonacci_small_numbers(self):
        self.assertEqual(self.fib(2), 1)
        self.assertEqual(self.fib(3), 2)
        self.assertEqual(self.fib(4), 3)
        self.assertEqual(self.fib(5), 5)

    def test_fibonacci_larger_number(self):
        self.assertEqual(self.fib(10), 55)
        self.assertEqual(self.fib(20), 6765)

    def test_fibonacci_negative(self):
        self.assertEqual(self.fib(-5), 0)

    def test_fibonacci_caching(self):
        # Call a number to populate cache
        result1 = self.fib(15)
        # Call again and ensure result is the same (should be cached)
        result2 = self.fib(15)
        self.assertEqual(result1, result2)
        self.assertEqual(result1, 610)

    def test_fibonacci_zero_and_one_multiple_times(self):
        for _ in range(5):
            self.assertEqual(self.fib(0), 0)
            self.assertEqual(self.fib(1), 1)


if __name__ == "__main__":
    unittest.main()
