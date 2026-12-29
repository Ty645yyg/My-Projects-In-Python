"""Reusable mathematical helper functions."""

from math import gcd
from typing import Iterable


def is_prime(number: int) -> bool:
    """Return True if number is a prime integer."""
    if not isinstance(number, int) or isinstance(number, bool):
        raise TypeError("number must be an integer")
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 2
    return True


def fibonacci(count: int) -> list[int]:
    """Return the first count numbers of the Fibonacci sequence."""
    if not isinstance(count, int) or isinstance(count, bool):
        raise TypeError("count must be an integer")
    if count < 0:
        raise ValueError("count cannot be negative")
    result = []
    a, b = 0, 1
    for _ in range(count):
        result.append(a)
        a, b = b, a + b
    return result


def lcm(a: int, b: int) -> int:
    """Return the least common multiple of two integers."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def mean(values: Iterable[float]) -> float:
    """Return the arithmetic mean of a non-empty iterable."""
    items = list(values)
    if not items:
        raise ValueError("values cannot be empty")
    return sum(items) / len(items)


if __name__ == "__main__":
    print("Primes below 20:", [n for n in range(20) if is_prime(n)])
    print("Fibonacci:", fibonacci(10))
    print("LCM of 12 and 18:", lcm(12, 18))
    print("Mean:", mean([4, 8, 10]))
