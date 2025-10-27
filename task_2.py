from typing import Callable, Generator
import re


def sum_profit(text: str, func: Callable) -> float:
    """
    Calculates the sum of all numeric values found
    in the input text using the provided generator function.

    Args:
        text (str): The input string containing numeric values.
        func (Callable[[str], Generator[str, None, None]]):
            A generator function that extracts numbers from the text.

    Returns:
        float: The total sum of all extracted numbers.
    """

    profit = 0
    for number in func(text):
        profit += float(number)
    return profit


def generator_numbers(text: str) -> Generator[str, None, None]:
    """
    Generates all valid numbers separated by spaces from the input text.

    Args:
        text (str): The input string to analyze.

    Yields:
        str: A found valid number in the text.
    """

    numbers = re.findall(r'(?<=\s)\d+(?:\.\d+)?(?=\s)', text)
    for number in numbers:
        yield number


# Example usage
test_text = (
    "The total income of the employee consists of several parts: "
    "1000.01 as the main income, "
    "supplemented by additional receipts of 27.45 and 324.00 dollars."
)
total_income = sum_profit(test_text, generator_numbers)
print(f"Total income: {total_income}")
