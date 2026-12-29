"""D02.Q02: Count occurrences of a target (reference solution)

Invariant: `total` is the number of matches among the items read so far.
Idiom: booleans are integers, so `sum(value == target for value in values)` counts matches.

Complexity: O(n) time, O(1) extra space (a generator does not build a list).
Java comparison: stream().filter(v -> v == target).count().

Run the tests:
    uv run pytest tests/dsa/d02/test_d02_q02_count_occurrences.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d02_arrays_lists.d02_q02_count_occurrences
"""

from collections.abc import Sequence


def count_occurrences(values: Sequence[int], target: int) -> int:
    """Return the number of items equal to `target`."""
    return sum(value == target for value in values)


if __name__ == "__main__":
    print(count_occurrences([1, 2, 1, 1], 1))
