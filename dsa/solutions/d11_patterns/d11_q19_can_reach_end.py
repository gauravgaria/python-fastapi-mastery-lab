"""D11.Q19: Can the last position be reached? (reference solution)

Invariant: `furthest` is the largest index reachable using the positions examined so far, and
every index up to it is reachable (any shorter jump is allowed). If the current index is beyond
it, the walk is stuck.

Dry run [3,2,1,0,4]: furthest 3 after index 0, stays 3; index 4 > 3 -> False.

Brute force: search all jumps, exponential without memoisation; DP is O(n^2).
Complexity: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q19_can_reach_end.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q19_can_reach_end
"""

from collections.abc import Sequence


def can_reach_end(jumps: Sequence[int]) -> bool:
    """Return True if the last index is reachable from index 0."""
    if len(jumps) == 0:
        raise ValueError("jumps must not be empty")
    furthest = 0
    reachable = True
    for index, jump in enumerate(jumps):
        if jump < 0:
            raise ValueError("jumps must not be negative")
        if index > furthest:
            reachable = False
        elif reachable:
            furthest = max(furthest, index + jump)
    return reachable


def _brute_force(jumps: Sequence[int]) -> bool:
    reachable = {0}
    for index, jump in enumerate(jumps):
        if index in reachable:
            reachable.update(range(index + 1, min(index + jump, len(jumps) - 1) + 1))
    return len(jumps) - 1 in reachable


if __name__ == "__main__":
    print(can_reach_end([2, 3, 1, 1, 4]), can_reach_end([3, 2, 1, 0, 4]))
