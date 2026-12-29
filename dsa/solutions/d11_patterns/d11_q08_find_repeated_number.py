"""D11.Q08: Find the repeated number without extra space (reference solution)

Idea: treat index i as a node with one edge to index values[i]. Index 0 is never a target
because values are 1..n, so the walk from 0 has a tail leading into a cycle, and the entry of
that cycle is a value that two different indexes point to: the repeated number.

This works only under the stated constraints. For general data use a set or Counter (C07).

Brute force: a set of seen values, O(n) space.
Complexity: O(n) time (including validation), O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q08_find_repeated_number.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q08_find_repeated_number
"""

from collections.abc import Sequence


def find_repeated_number(values: Sequence[int]) -> int:
    """Return the number that appears more than once."""
    size = len(values)
    if size < 2 or any(not 1 <= value < size for value in values):
        raise ValueError("expected n + 1 values, each within 1..n")
    slow = fast = 0
    while True:
        slow = values[slow]
        fast = values[values[fast]]
        if slow == fast:
            break
    walker = 0
    while walker != slow:
        walker, slow = values[walker], values[slow]
    return walker


def _brute_force(values: Sequence[int]) -> int:
    seen: set[int] = set()
    for value in values:
        if value in seen:
            return value
        seen.add(value)
    raise ValueError("no repeated value")


if __name__ == "__main__":
    print(find_repeated_number([1, 3, 4, 2, 2]))
