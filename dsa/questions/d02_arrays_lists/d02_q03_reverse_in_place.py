"""D02.Q03: Reverse a list in place with two pointers

Level: Beginner   Estimated time: 15 minutes   Priority: A
Prerequisites: D02.L01
Concept note: dsa/concepts/d02_arrays_lists.md

Objective: swap from both ends towards the middle.

Contract: reverse `values` in place and return None. Do not call reverse or reversed, and do
not use slicing.
Examples: [1, 2, 3, 4] becomes [4, 3, 2, 1]
Edge cases: empty list, one item, odd length (the middle stays), duplicates.
Complexity target: O(n) time, O(1) extra space.

Run the tests:
    uv run pytest tests/dsa/d02/test_d02_q03_reverse_in_place.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d02_arrays_lists.d02_q03_reverse_in_place
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D02.Q03 1
"""


def reverse_in_place(values: list[int]) -> None:
    """Reverse `values` without creating another list."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D02.Q03 reverse_in_place: not implemented yet")


if __name__ == "__main__":
    numbers = [1, 2, 3, 4]
    reverse_in_place(numbers)
    print(numbers)
