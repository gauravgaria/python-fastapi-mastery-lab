"""D11.Q19: Can the last position be reached?

Level: Intermediate   Estimated time: 15 minutes   Priority: B
Prerequisites: D02.L01
Concept note: dsa/concepts/d11_greedy.md

Objective: keep a single best reach instead of exploring every path.

Contract: starting at index 0, from index i you may move forward between 1 and jumps[i]
positions. Return True if the last index is reachable. ValueError for empty input or a negative
jump. Do not modify the input.
Examples: [2, 3, 1, 1, 4] -> True; [3, 2, 1, 0, 4] -> False; [0] -> True
Edge cases: one element, zeros that can or cannot be jumped over, huge jumps.
Complexity target: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q19_can_reach_end.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q19_can_reach_end
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q19 1
"""

from collections.abc import Sequence


def can_reach_end(jumps: Sequence[int]) -> bool:
    """Return True if the last index is reachable from index 0."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D11.Q19 can_reach_end: not implemented yet")


if __name__ == "__main__":
    print(can_reach_end([2, 3, 1, 1, 4]), can_reach_end([3, 2, 1, 0, 4]))
