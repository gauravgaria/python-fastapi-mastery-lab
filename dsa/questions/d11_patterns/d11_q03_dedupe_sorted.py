"""D11.Q03: Remove duplicates from sorted data in place

Level: Beginner   Estimated time: 15 minutes   Priority: A
Prerequisites: D02.Q03
Concept note: dsa/concepts/d11_two_pointers.md

Objective: use a read pointer and a write pointer on the same list.

Contract: `values` is sorted ascending. Rearrange it so that the first k positions hold each
distinct value once, in order, and return k. The list keeps its length; what is left after
position k does not matter. Use O(1) extra space. This differs from C05
(coding_problems/questions/c05_remove_duplicates.py), which returns a new list from unsorted
input.
Examples: [1, 1, 2, 3, 3] -> returns 3 and the list starts with 1, 2, 3
Edge cases: empty list, one item, all equal, no duplicates.
Complexity target: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q03_dedupe_sorted.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q03_dedupe_sorted
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q03 1
"""


def dedupe_sorted(values: list[int]) -> int:
    """Move the distinct values to the front and return how many there are."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D11.Q03 dedupe_sorted: not implemented yet")


if __name__ == "__main__":
    numbers = [1, 1, 2, 3, 3]
    length = dedupe_sorted(numbers)
    print(length, numbers[:length])
