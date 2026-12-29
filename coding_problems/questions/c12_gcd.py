"""C12: Greatest common divisor (Euclid)

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: while loops, modulo, recursion

Implement Euclid's algorithm. Do not call math.gcd.

Contract: any two ints; the result is never negative; gcd(0, 0) is 0.
Examples: (48, 18) -> 6, (-8, 12) -> 4, (0, 5) -> 5

Run the tests:
    uv run pytest tests/coding_problems/test_c12_gcd.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c12_gcd
"""


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of `a` and `b`."""
    # TODO: repeat with the pair (b, a % b)
    raise NotImplementedError("C12 gcd: not implemented yet")


if __name__ == "__main__":
    print(gcd(48, 18))
