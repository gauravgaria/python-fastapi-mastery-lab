"""C09: Missing number

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: arithmetic series, validation

`numbers` holds n distinct integers taken from 0..n (inclusive). Exactly one value of that
range is absent: return it.

Contract: order is arbitrary. Raise ValueError if a value is outside 0..n or repeated.
Examples: [3, 0, 1] -> 2, [] -> 0, [0] -> 1

Run the tests:
    uv run pytest tests/coding_problems/test_c09_missing_number.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c09_missing_number
"""

from collections.abc import Sequence


def missing_number(numbers: Sequence[int]) -> int:
    """Return the value of 0..len(numbers) that is not present."""
    # TODO: validate, then compare the expected and actual sums
    raise NotImplementedError("C09 missing_number: not implemented yet")


if __name__ == "__main__":
    print(missing_number([3, 0, 1]))
