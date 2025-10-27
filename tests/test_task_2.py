import unittest

from task_2 import sum_profit, generator_numbers


class TestSumProfitAndGeneratorNumbers(unittest.TestCase):
    def test_generator_numbers_basic(self):
        text = "Income: 100.50 and 200.75 and 300 - money"
        result = list(generator_numbers(text))
        self.assertEqual(result, ['100.50', '200.75', '300'])

    def test_generator_numbers_no_numbers(self):
        text = "No numbers here!"
        result = list(generator_numbers(text))
        self.assertEqual(result, [])

    def test_generator_numbers_edge_cases(self):
        text = " 42  3.14 0.99 "
        result = list(generator_numbers(text))
        self.assertEqual(result, ['42', '3.14', '0.99'])

    def test_sum_profit_basic(self):
        text = "Salary 1000.01 bonus 27.45 and 324.00 "
        total = sum_profit(text, generator_numbers)
        self.assertAlmostEqual(total, 1000.01 + 27.45 + 324.00, places=2)

    def test_sum_profit_no_numbers(self):
        text = "No profit here"
        total = sum_profit(text, generator_numbers)
        self.assertEqual(total, 0)

    def test_sum_profit_with_integers_and_floats(self):
        text = " 10 20.5 30 40.75 "
        total = sum_profit(text, generator_numbers)
        self.assertAlmostEqual(total, 10 + 20.5 + 30 + 40.75, places=2)

    def test_sum_profit_with_negative_numbers(self):
        text = " 10 -20 30.5 -40.75 "
        total = sum_profit(text, generator_numbers)
        self.assertAlmostEqual(total, 10 + 30.5, places=2)

    def test_sum_profit_with_numbers_attached_to_words(self):
        text = "profit1000.01bonus 27.45and324.00"
        total = sum_profit(text, generator_numbers)
        self.assertAlmostEqual(total, 0, places=2)

    def test_generator_numbers_spaces_only(self):
        text = "profit: 3.14\n0.99 and 100 also "
        result = list(generator_numbers(text))
        self.assertEqual(result, ['100'])


if __name__ == "__main__":
    unittest.main()
