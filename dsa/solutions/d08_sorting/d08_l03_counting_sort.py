"""D08.L03: Counting sort for a bounded integer domain (reference solution)

Idea: count how often each key occurs. For plain integers, write each key back that many times.
For records, turn the counts into starting positions (prefix sums) and place each record at the
next free position of its key; walking the input in order keeps it stable.

Cost is O(n + k) time and O(n + k) memory. The table depends on the **range**, not on the
number of items: sorting [0, 10**12] would need a trillion counters. It is therefore not a
general-purpose sort. sorted and list.sort are stable O(n log n) comparison sorts that work for
any orderable type and are the right default.

Java comparison: the same with an int[] of size k.

Run the tests:
    uv run pytest tests/dsa/d08/test_d08_l03_counting_sort.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d08_sorting.d08_l03_counting_sort
"""

from collections.abc import Sequence


def counting_sort(values: Sequence[int], max_value: int) -> list[int]:
    """Return the values in ascending order using a count table."""
    _check_domain(values, max_value)
    counts = [0] * (max_value + 1)
    for value in values:
        counts[value] += 1
    return [value for value, count in enumerate(counts) for _ in range(count)]


def counting_sort_records(
    records: Sequence[tuple[int, str]], max_key: int
) -> list[tuple[int, str]]:
    """Return the records stably ordered by key."""
    _check_domain([key for key, _label in records], max_key)
    counts = [0] * (max_key + 1)
    for key, _label in records:
        counts[key] += 1
    start = 0
    for key, count in enumerate(counts):
        counts[key], start = start, start + count
    ordered: list[tuple[int, str]] = [(0, "")] * len(records)
    for record in records:
        ordered[counts[record[0]]] = record
        counts[record[0]] += 1
    return ordered


def _check_domain(keys: Sequence[int], max_key: int) -> None:
    if max_key < 0 or any(not 0 <= key <= max_key for key in keys):
        raise ValueError(f"keys must be within 0..{max_key}")


if __name__ == "__main__":
    print(counting_sort([3, 0, 3, 1], 3))
