"""C19: Factorial

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: loops, recursion limits, input validation

Return n! = 1 * 2 * ... * n. Do not call math.factorial.

Contract: 0! is 1. Raise TypeError if `n` is not an int (bool is not accepted) and ValueError
if it is negative. n = 2000 must work.
Examples: 0 -> 1, 5 -> 120

Run the tests:
    uv run pytest tests/coding_problems/test_c19_factorial.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c19_factorial
"""


def factorial(n: int) -> int:
    """Return n factorial."""
    # TODO: validate the type and sign, then multiply in a loop
    raise NotImplementedError("C19 factorial: not implemented yet")


if __name__ == "__main__":
    print(factorial(5))
