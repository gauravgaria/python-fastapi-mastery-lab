"""C14: Two Sum / pair sum (reference solution)

Approach: walk once, asking whether the complement was already seen; remember the first
index of each value.

Alternatives: two nested loops, O(n^2); sort with two pointers, O(n log n), which loses the
original indexes unless carried along.

Edge cases: the same element must not be used twice; negative values.
Complexity: O(n) average time, O(n) space.

Run the tests:
    uv run pytest tests/coding_problems/test_c14_two_sum.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c14_two_sum
"""

from collections.abc import Sequence


def two_sum(numbers: Sequence[int], target: int) -> tuple[int, int] | None:
    """Return the index pair described above."""
    first_index: dict[int, int] = {}
    for index, number in enumerate(numbers):
        if (other := first_index.get(target - number)) is not None:
            return other, index
        first_index.setdefault(number, index)
    return None


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))
