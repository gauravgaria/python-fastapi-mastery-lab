"""D07.L03: Exponential search (reference solution)

Idea: double a bound until values[bound] >= target. The target, if present, is then between
bound // 2 and bound. That range has size O(i), so the binary search inside it costs O(log i).

Always check `bound < len(values)` before reading values[bound].

Complexity: O(log i) time, O(1) space, against O(log n) for plain binary search.
Java comparison: there is no JDK method; the range is fed to Arrays.binarySearch(a, from, to).

Run the tests:
    uv run pytest tests/dsa/d07/test_d07_l03_exponential_search.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d07_searching.d07_l03_exponential_search
"""

from bisect import bisect_left
from collections.abc import Sequence


def find_range(values: Sequence[int], target: int) -> tuple[int, int]:
    """Return the inclusive index range that can hold `target`."""
    size = len(values)
    if size == 0:
        return 0, -1
    bound = 1
    while bound < size and values[bound] < target:
        bound *= 2
    return bound // 2, min(bound, size - 1)


def exponential_search(values: Sequence[int], target: int) -> int:
    """Return an index of `target` in sorted `values`, or -1."""
    low, high = find_range(values, target)
    index = bisect_left(values, target, low, high + 1)
    return index if index <= high and values[index] == target else -1


if __name__ == "__main__":
    print(find_range(range(1, 11), 6), exponential_search(range(1, 11), 6))
