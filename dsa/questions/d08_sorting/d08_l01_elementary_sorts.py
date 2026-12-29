"""D08.L01: Bubble, selection and insertion sort

Level: Beginner   Estimated time: 45 minutes   Priority: B
Prerequisites: D02.L01
Concept note: dsa/concepts/d08_sorting.md

Objective: implement three quadratic sorts in place and compare their comparisons and
stability.

Contract: each function sorts `items` in place, using only `<` to compare items, and returns
the number of item comparisons made. Do not call sort or sorted.
- bubble_sort: compare neighbours; each pass ignores the already sorted tail; stop after a pass
  with no swap
- selection_sort: for each position find the minimum of the remainder (the first one on ties)
  and swap it into place
- insertion_sort: take the next item and move it left past strictly larger items
Examples: [3, 1, 2] becomes [1, 2, 3]; bubble_sort on sorted [1, 2, 3, 4] returns 3
Edge cases: empty list, one item, sorted input, reversed input, duplicates.

Run the tests:
    uv run pytest tests/dsa/d08/test_d08_l01_elementary_sorts.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d08_sorting.d08_l01_elementary_sorts
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D08.L01 1
"""


def bubble_sort[T](items: list[T]) -> int:
    """Sort in place with bubble sort and return the comparison count."""
    # TODO: shrink the unsorted prefix and stop early when nothing moved
    raise NotImplementedError("D08.L01 bubble_sort: not implemented yet")


def selection_sort[T](items: list[T]) -> int:
    """Sort in place with selection sort and return the comparison count."""
    # TODO: find the smallest remaining item, then swap once
    raise NotImplementedError("D08.L01 selection_sort: not implemented yet")


def insertion_sort[T](items: list[T]) -> int:
    """Sort in place with insertion sort and return the comparison count."""
    # TODO: shift larger items right, then drop the current item into the gap
    raise NotImplementedError("D08.L01 insertion_sort: not implemented yet")


if __name__ == "__main__":
    numbers = [5, 2, 4, 1]
    print(insertion_sort(numbers), numbers)
