"""D09.Q01: Numbers from n down to 1 (reference solution)

Idea: the list for n is n followed by the list for n - 1; the empty list is the base case.
Keeping the function pure lets tests check values, while the wrapper only handles output.

Complexity: the simple form below copies lists at each level, O(n^2) element copies in total.
Appending into one accumulator from a nested helper is O(n). Recursion depth is n.
Java comparison: the same recursion; in real code use list(range(n, 0, -1)).

Run the tests:
    uv run pytest tests/dsa/d09/test_d09_q01_descending_sequence.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d09_recursion.d09_q01_descending_sequence
"""


def descending_sequence(n: int) -> list[int]:
    """Return the numbers n, n-1, ..., 1."""
    if n < 0:
        raise ValueError("n must not be negative")
    result: list[int] = []

    def collect(current: int) -> None:
        if current > 0:
            result.append(current)
            collect(current - 1)

    collect(n)
    return result


def print_descending(n: int) -> None:
    """Print the sequence on one line."""
    print(*descending_sequence(n))


if __name__ == "__main__":
    print_descending(5)
