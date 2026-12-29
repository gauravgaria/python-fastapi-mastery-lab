"""D08.L02: Merge sort and quicksort

Level: Intermediate   Estimated time: 75 minutes   Priority: A
Prerequisites: D09.L01, D08.L01
Concept note: dsa/concepts/d08_sorting.md

Objective: implement divide and conquer sorting and state each invariant.

Contract (compare items with `<` only; do not call sort, sorted or heapq):
- merge: combine two sorted lists into a new sorted list; on ties take from `left` first
- merge_sort: return a new stably sorted list, leaving the input unchanged
- partition(items, low, high): rearrange items[low..high] (inclusive, low <= high) around one
  pivot value taken from that range and return (first, last) of the block equal to the pivot:
  everything before first is smaller, everything after last is larger
- quick_sort: sort in place using partition. It must cope with 5000 sorted, reversed or equal
  items without RecursionError
Examples: merge([1, 4], [2, 3]) -> [1, 2, 3, 4]; partition([3, 1, 3, 2], 0, 3) with pivot 3
gives (2, 3)
Edge cases: empty and one-item input, duplicates, already sorted, reverse sorted.

Run the tests:
    uv run pytest tests/dsa/d08/test_d08_l02_merge_and_quick_sort.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d08_sorting.d08_l02_merge_and_quick_sort
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D08.L02 1
"""

from collections.abc import Sequence


def merge[T](left: Sequence[T], right: Sequence[T]) -> list[T]:
    """Merge two sorted sequences into a new sorted list."""
    # TODO: two indexes; append the leftovers at the end
    raise NotImplementedError("D08.L02 merge: not implemented yet")


def merge_sort[T](items: Sequence[T]) -> list[T]:
    """Return a stably sorted copy."""
    # TODO: split in halves, sort both, merge
    raise NotImplementedError("D08.L02 merge_sort: not implemented yet")


def partition[T](items: list[T], low: int, high: int) -> tuple[int, int]:
    """Partition items[low..high] and return the bounds of the pivot block."""
    # TODO: keep three regions: smaller, equal, larger
    raise NotImplementedError("D08.L02 partition: not implemented yet")


def quick_sort[T](items: list[T]) -> None:
    """Sort `items` in place."""
    # TODO: recurse into the smaller side and loop on the other to keep the stack shallow
    raise NotImplementedError("D08.L02 quick_sort: not implemented yet")


if __name__ == "__main__":
    numbers = [3, 1, 3, 2]
    quick_sort(numbers)
    print(merge_sort([5, 2, 4]), numbers)
