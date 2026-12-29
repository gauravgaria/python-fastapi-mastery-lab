"""C20: Primality (reference solution)

Approach: trial division by 2 and then odd numbers up to the integer square root.

Alternatives: the Sieve of Eratosthenes for many queries; Miller-Rabin for very large values.

Note: math.isqrt is exact, while int(n ** 0.5) can be wrong for large n.
Complexity: O(sqrt(n)) time, O(1) space.

Run the tests:
    uv run pytest tests/coding_problems/test_c20_primality.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c20_primality
"""

from math import isqrt


def is_prime(number: int) -> bool:
    """Return True if `number` is prime."""
    if number < 2:
        return False
    if number % 2 == 0:
        return number == 2
    return all(number % divisor for divisor in range(3, isqrt(number) + 1, 2))


if __name__ == "__main__":
    print([n for n in range(30) if is_prime(n)])
