"""C19: Factorial (reference solution)

Approach: a simple loop; Python integers grow without overflow.

Alternatives: recursion hits the default recursion limit of about 1000 frames; math.prod or
math.factorial in real code.

Note: bool is a subclass of int, so it needs an explicit check.
Complexity: n multiplications; the cost of each grows with the size of the result.

Run the tests:
    uv run pytest tests/coding_problems/test_c19_factorial.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c19_factorial
"""


def factorial(n: int) -> int:
    """Return n factorial."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an int")
    if n < 0:
        raise ValueError("n must not be negative")
    result = 1
    for factor in range(2, n + 1):
        result *= factor
    return result


if __name__ == "__main__":
    print(factorial(5))
