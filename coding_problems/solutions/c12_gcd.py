"""C12: Greatest common divisor (Euclid) (reference solution)

Approach: gcd(a, b) == gcd(b, a mod b) until b is zero.

Alternatives: recursion (Python has no tail-call elimination); math.gcd in real code.

Note: Python's % takes the sign of the divisor, unlike Java's, hence abs() on the way in.
Complexity: O(log(min(a, b))) iterations, O(1) space.

Run the tests:
    uv run pytest tests/coding_problems/test_c12_gcd.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c12_gcd
"""


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of `a` and `b`."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    print(gcd(48, 18))
