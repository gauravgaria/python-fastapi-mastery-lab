"""D09.Q02: Sum of the first n positive integers (reference solution)

    version     time   extra space
    recursive   O(n)   O(n) stack, limited by the recursion limit
    iterative   O(n)   O(1)
    formula     O(1)   O(1)

Use n * (n + 1) // 2 with floor division: `/` returns a float and loses precision for large n.
Python integers have arbitrary precision, unlike Java's int or long.

Run the tests:
    uv run pytest tests/dsa/d09/test_d09_q02_sum_first_n.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d09_recursion.d09_q02_sum_first_n
"""


def sum_recursive(n: int) -> int:
    """Return 1 + ... + n recursively."""
    _require_non_negative(n)
    return 0 if n == 0 else n + sum_recursive(n - 1)


def sum_iterative(n: int) -> int:
    """Return 1 + ... + n with a loop."""
    _require_non_negative(n)
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


def sum_formula(n: int) -> int:
    """Return 1 + ... + n in constant time."""
    _require_non_negative(n)
    return n * (n + 1) // 2


def _require_non_negative(n: int) -> None:
    if n < 0:
        raise ValueError("n must not be negative")


if __name__ == "__main__":
    print(sum_recursive(4), sum_iterative(4), sum_formula(4))
