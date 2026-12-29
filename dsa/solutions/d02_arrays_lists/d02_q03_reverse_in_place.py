"""D02.Q03: Reverse a list in place with two pointers (reference solution)

Invariant: everything outside the range [left, right] is already in its final position.

Dry run [1,2,3,4]: swap ends -> [4,2,3,1], move in; swap -> [4,3,2,1]; pointers cross.

Complexity: n // 2 swaps, O(n) time, O(1) extra space.
Java comparison: Collections.reverse does the same; Python swaps with `a, b = b, a`.
In real code use values.reverse() in place, or values[::-1] for a reversed copy.

Run the tests:
    uv run pytest tests/dsa/d02/test_d02_q03_reverse_in_place.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d02_arrays_lists.d02_q03_reverse_in_place
"""


def reverse_in_place(values: list[int]) -> None:
    """Reverse `values` without creating another list."""
    left, right = 0, len(values) - 1
    while left < right:
        values[left], values[right] = values[right], values[left]
        left += 1
        right -= 1


if __name__ == "__main__":
    numbers = [1, 2, 3, 4]
    reverse_in_place(numbers)
    print(numbers)
