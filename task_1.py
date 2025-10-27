from typing import Callable


def caching_fibonacci() -> Callable[[int], int]:
    """
    Returns a Fibonacci function that uses memoization (caching)
    to efficiently compute Fibonacci numbers.

    Usage:
        fib = caching_fibonacci()
        print(fib(55))  # Efficiently computes the 55th Fibonacci number
    """

    cache = {}

    def fibonacci(input_number: int) -> int:
        if input_number <= 0:
            return 0
        elif input_number == 1:
            return 1
        elif input_number in cache:
            return cache[input_number]
        else:
            cache[input_number] = fibonacci(
                input_number - 1) + fibonacci(input_number - 2)
            return cache[input_number]

    return fibonacci


# Example usage
fib = caching_fibonacci()
print(fib(15))
