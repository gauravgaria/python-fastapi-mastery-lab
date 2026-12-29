"""C20: Primality

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: math.isqrt, all()

Decide whether an integer is prime.

Contract: any int; numbers below 2 are not prime. Must handle a number near 10**12 quickly.
Examples: 2 -> True, 9 -> False, 1 -> False, 97 -> True

Run the tests:
    uv run pytest tests/coding_problems/test_c20_primality.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c20_primality
"""

from math import isqrt


def is_prime(number: int) -> bool:
    """Return True if `number` is prime."""
    # TODO: handle small cases, then only test divisors up to the square root
    raise NotImplementedError("C20 is_prime: not implemented yet")


if __name__ == "__main__":
    print([n for n in range(30) if is_prime(n)])
