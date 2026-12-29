"""C10: Swap without a third variable

Difficulty: Beginner   Estimated time: 5 minutes
Concepts: tuple packing and unpacking

Return the two values in swapped order without introducing a third named variable.

Contract: works for any two objects; returns `(second, first)`; the objects themselves are not
copied.
Example: (1, "x") -> ("x", 1)

Run the tests:
    uv run pytest tests/coding_problems/test_c10_swap.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c10_swap
"""


def swap[A, B](first: A, second: B) -> tuple[B, A]:
    """Return the arguments in reverse order."""
    # TODO: rebind both names in one statement, then return them
    raise NotImplementedError("C10 swap: not implemented yet")


if __name__ == "__main__":
    print(swap(1, "x"))
