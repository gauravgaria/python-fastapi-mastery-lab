"""D07.L02: Binary search, iterative and recursive (reference solution)

Invariant: if the target is present, it lies in the inclusive range [low, high]. Each step
discards the half that cannot contain it, and the range strictly shrinks, so the loop ends.

Dry run [1,3,5,7] for 5: low=0 high=3, mid=1 (3 < 5) -> low=2; mid=2 (5) -> found.

With duplicates, which matching index is returned depends on the path; use bisect_left (or
D11.Q14) when the first occurrence matters.

The recursive version passes indexes rather than slices; values[mid + 1:] would copy and turn
O(log n) into O(n).

Java comparison: Arrays.binarySearch returns -(insertion point) - 1 when absent. Python has no
integer overflow in (low + high) // 2.

Run the tests:
    uv run pytest tests/dsa/d07/test_d07_l02_binary_search.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d07_searching.d07_l02_binary_search
"""

from bisect import bisect_left
from collections.abc import Sequence


def binary_search_iterative(values: Sequence[int], target: int) -> int:
    """Return an index of `target` in sorted `values`, or -1."""
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_recursive(values: Sequence[int], target: int) -> int:
    """Return an index of `target` using recursion, or -1."""

    def search(low: int, high: int) -> int:
        if low > high:
            return -1
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            return search(mid + 1, high)
        return search(low, mid - 1)

    return search(0, len(values) - 1)


def insertion_point(values: Sequence[int], target: int) -> int:
    """Return the leftmost insertion index, using bisect."""
    return bisect_left(values, target)


if __name__ == "__main__":
    print(binary_search_iterative([1, 3, 5, 7], 5), insertion_point([1, 3, 3, 5], 3))
