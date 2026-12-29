"""C10: Swap without a third variable (reference solution)

Approach: the right side builds a tuple, the left side unpacks it, so no temporary name is
needed.

Alternatives: arithmetic or XOR tricks work only for numbers and are harder to read.

Complexity: O(1).
Java comparison: Java needs a temporary variable.

Run the tests:
    uv run pytest tests/coding_problems/test_c10_swap.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c10_swap
"""


def swap[A, B](first: A, second: B) -> tuple[B, A]:
    """Return the arguments in reverse order."""
    first, second = second, first
    return first, second


if __name__ == "__main__":
    print(swap(1, "x"))
