"""D08.L03: Counting sort for a bounded integer domain

Level: Intermediate   Estimated time: 30 minutes   Priority: B
Prerequisites: D08.L01
Concept note: dsa/concepts/d08_sorting.md

Objective: sort without comparisons when keys are small non-negative integers.

Contract (do not call sort or sorted):
- counting_sort(values, max_value): a new ascending list. Every value must satisfy
  0 <= value <= max_value, otherwise ValueError (also when max_value < 0)
- counting_sort_records(records, max_key): records are (key, label) pairs; return them ordered
  by key, keeping the original order of equal keys (stable); same domain rule for keys
Examples: ([3, 0, 3, 1], 3) -> [0, 1, 3, 3]
Edge cases: empty input, value equal to max_value, value out of range, sparse domain.
Complexity target: O(n + k) time and space, where k = max_value + 1.

Run the tests:
    uv run pytest tests/dsa/d08/test_d08_l03_counting_sort.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d08_sorting.d08_l03_counting_sort
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D08.L03 1
"""

from collections.abc import Sequence


def counting_sort(values: Sequence[int], max_value: int) -> list[int]:
    """Return the values in ascending order using a count table."""
    # TODO: one counter per possible value
    raise NotImplementedError("D08.L03 counting_sort: not implemented yet")


def counting_sort_records(
    records: Sequence[tuple[int, str]], max_key: int
) -> list[tuple[int, str]]:
    """Return the records stably ordered by key."""
    # TODO: counts become starting positions
    raise NotImplementedError("D08.L03 counting_sort_records: not implemented yet")


if __name__ == "__main__":
    print(counting_sort([3, 0, 3, 1], 3))
