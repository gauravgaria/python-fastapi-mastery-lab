"""D11.Q16: Maximise the minimum distance between placements (reference solution)

Monotonicity: if a minimum distance d can be achieved, so can any smaller one. Search for the
largest feasible d.

Feasibility of d: sort, take the first position, then greedily take every position at least d
after the last taken one. Taking the earliest possible never reduces the room that is left.

Note the upper-middle (low + high + 1) // 2: when keeping `low = mid`, the lower middle would
loop forever.

Brute force: all C(n, count) choices.
Complexity: O(n log n + n log R) time, O(n) for the sorted copy.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q16_max_min_distance.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q16_max_min_distance
"""

from collections.abc import Sequence
from itertools import combinations, pairwise


def max_min_distance(positions: Sequence[int], count: int) -> int:
    """Return the best achievable minimum distance."""
    if not 2 <= count <= len(positions):
        raise ValueError("count must be between 2 and len(positions)")
    ordered = sorted(positions)
    low, high = 0, (ordered[-1] - ordered[0]) // (count - 1)
    while low < high:
        distance = (low + high + 1) // 2
        if _placeable(ordered, distance) >= count:
            low = distance
        else:
            high = distance - 1
    return low


def _placeable(ordered: Sequence[int], distance: int) -> int:
    placed, last = 1, ordered[0]
    for position in ordered:
        if position - last >= distance:
            placed, last = placed + 1, position
    return placed


def _brute_force(positions: Sequence[int], count: int) -> int:
    return max(
        min(b - a for a, b in pairwise(chosen)) for chosen in combinations(sorted(positions), count)
    )


if __name__ == "__main__":
    print(max_min_distance([1, 2, 8, 4, 9], 3))
