"""D08.L02: Merge sort and quicksort (reference solution)

Merge invariant: the output holds the smallest items of both inputs in order; taking from the
left on ties is what makes merge sort stable.

Partition invariant (three-way, "Dutch national flag"): [low, lt) is smaller, [lt, index) is
equal, (gt, high] is larger, and [index, gt] is unexamined.

                average      worst       extra space            stable
    merge sort  O(n log n)   O(n log n)  O(n)                   yes
    quicksort   O(n log n)   O(n^2)      O(log n) average stack no

A middle pivot avoids the classic worst case on sorted data, three-way partitioning handles
duplicates, and recursing into the smaller side while looping on the larger bounds the stack to
O(log n). A crafted input can still make this pivot choice quadratic.

Java comparison: Arrays.sort uses dual-pivot quicksort for primitives and Timsort for objects.
Python's sorted is Timsort: stable and O(n) on sorted data.
Use in practice: merging sorted runs is how external sorting handles data larger than memory.

Run the tests:
    uv run pytest tests/dsa/d08/test_d08_l02_merge_and_quick_sort.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d08_sorting.d08_l02_merge_and_quick_sort
"""

from collections.abc import Sequence


def merge[T](left: Sequence[T], right: Sequence[T]) -> list[T]:
    """Merge two sorted sequences into a new sorted list."""
    merged: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if right[j] < left[i]:
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort[T](items: Sequence[T]) -> list[T]:
    """Return a stably sorted copy."""
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    return merge(merge_sort(items[:middle]), merge_sort(items[middle:]))


def partition[T](items: list[T], low: int, high: int) -> tuple[int, int]:
    """Partition items[low..high] and return the bounds of the pivot block."""
    pivot = items[(low + high) // 2]
    smaller, index, larger = low, low, high
    while index <= larger:
        if items[index] < pivot:
            items[smaller], items[index] = items[index], items[smaller]
            smaller += 1
            index += 1
        elif pivot < items[index]:
            items[index], items[larger] = items[larger], items[index]
            larger -= 1
        else:
            index += 1
    return smaller, larger


def quick_sort[T](items: list[T]) -> None:
    """Sort `items` in place."""

    def sort(low: int, high: int) -> None:
        while low < high:
            first, last = partition(items, low, high)
            if first - low < high - last:
                sort(low, first - 1)
                low = last + 1
            else:
                sort(last + 1, high)
                high = first - 1

    sort(0, len(items) - 1)


if __name__ == "__main__":
    numbers = [3, 1, 3, 2]
    quick_sort(numbers)
    print(merge_sort([5, 2, 4]), numbers)
