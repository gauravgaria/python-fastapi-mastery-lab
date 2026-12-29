"""D11.Q16: Maximise the minimum distance between placements

Level: Advanced   Estimated time: 25 minutes   Priority: C
Prerequisites: D11.Q15
Concept note: dsa/concepts/d11_binary_search_patterns.md

Objective: binary search for the largest feasible value.

Contract: choose `count` of the given integer positions (each list entry at most once; the list
is unsorted and may repeat a coordinate) so that the smallest distance between any two chosen
ones is as large as possible, and return that distance. ValueError unless
2 <= count <= len(positions). Do not modify the input.
Examples: ([1, 2, 8, 4, 9], 3) -> 3; ([5, 5], 2) -> 0
Edge cases: count equal to the number of positions, duplicate coordinates, huge coordinates.
Complexity target: O(n log n + n log R) for the coordinate range R.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q16_max_min_distance.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q16_max_min_distance
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q16 1
"""

from collections.abc import Sequence
from itertools import combinations, pairwise


def max_min_distance(positions: Sequence[int], count: int) -> int:
    """Return the best achievable minimum distance."""
    # TODO: sort, test one distance greedily, binary search the largest that works
    raise NotImplementedError("D11.Q16 max_min_distance: not implemented yet")


if __name__ == "__main__":
    print(max_min_distance([1, 2, 8, 4, 9], 3))
