"""D11.Q08: Find the repeated number without extra space

Level: Advanced   Estimated time: 20 minutes   Priority: B
Prerequisites: D11.Q07
Concept note: dsa/concepts/d11_fast_slow_pointers.md

Objective: read an array as a linked structure and apply cycle detection.

Contract: `values` holds n + 1 integers, each between 1 and n, and exactly one number occurs
more than once (possibly many times). Return it. Do not modify the input, use O(1) extra space
(no dict, set or sorting) and O(n) time. Raise ValueError when there are fewer than two values
or one is outside 1..n. This is narrower than C07
(coding_problems/questions/c07_find_duplicates.py), which lists all duplicates of any data.
Examples: [1, 3, 4, 2, 2] -> 2; [3, 3, 3, 3] -> 3
Edge cases: two values, the repeated number appearing many times, out-of-range input.
Complexity target: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q08_find_repeated_number.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q08_find_repeated_number
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q08 1
"""

from collections.abc import Sequence


def find_repeated_number(values: Sequence[int]) -> int:
    """Return the number that appears more than once."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D11.Q08 find_repeated_number: not implemented yet")


if __name__ == "__main__":
    print(find_repeated_number([1, 3, 4, 2, 2]))
