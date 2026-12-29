"""D08.L01: Bubble, selection and insertion sort (reference solution)

    sort        best    worst   stable   swaps or moves
    bubble      O(n)    O(n^2)  yes      many
    selection   O(n^2)  O(n^2)  no       at most n - 1
    insertion   O(n)    O(n^2)  yes      one move per inversion

All are in place with O(1) extra space. Stable means equal keys keep their original order.
Selection sort is unstable because a long-distance swap can jump one equal item over another.

Insertion sort is genuinely useful for small or nearly sorted data; CPython's Timsort uses a
binary insertion sort for short runs.
Java comparison: the same algorithms; production code calls sort.

Run the tests:
    uv run pytest tests/dsa/d08/test_d08_l01_elementary_sorts.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d08_sorting.d08_l01_elementary_sorts
"""


def bubble_sort[T](items: list[T]) -> int:
    """Sort in place with bubble sort and return the comparison count."""
    comparisons = 0
    for end in range(len(items) - 1, 0, -1):
        swapped = False
        for index in range(end):
            comparisons += 1
            if items[index + 1] < items[index]:
                items[index], items[index + 1] = items[index + 1], items[index]
                swapped = True
        if not swapped:
            break
    return comparisons


def selection_sort[T](items: list[T]) -> int:
    """Sort in place with selection sort and return the comparison count."""
    comparisons = 0
    for start in range(len(items) - 1):
        smallest = start
        for index in range(start + 1, len(items)):
            comparisons += 1
            if items[index] < items[smallest]:
                smallest = index
        items[start], items[smallest] = items[smallest], items[start]
    return comparisons


def insertion_sort[T](items: list[T]) -> int:
    """Sort in place with insertion sort and return the comparison count."""
    comparisons = 0
    for position in range(1, len(items)):
        current = items[position]
        index = position - 1
        while index >= 0:
            comparisons += 1
            if not current < items[index]:
                break
            items[index + 1] = items[index]
            index -= 1
        items[index + 1] = current
    return comparisons


if __name__ == "__main__":
    numbers = [5, 2, 4, 1]
    print(insertion_sort(numbers), numbers)
