"""D01.L01: Counting operations and growth rates

Level: Beginner   Estimated time: 30 minutes   Priority: A
Prerequisites: none
Concept note: dsa/concepts/d01_complexity_python.md

Objective: connect loops, halving and branching recursion to O(1), O(log n), O(n), O(n^2) and
exponential growth by counting operations instead of timing them.

Contract: each function returns a count that does not depend on the machine.
- first_item: (first value or None when empty, number of elements read: 0 or 1)
- search_with_count: (index of first match or -1, number of equality comparisons)
- pair_comparisons: compare every unordered pair once and return how many pairs were compared
- halving_steps: how many times n can be floor-halved until it reaches 1; ValueError if n < 1
- branching_calls: number of calls made by T(n) = T(n-1) + T(n-2) with T(0) and T(1) as leaves,
  counting the outer call; ValueError if n < 0
- doubling_copies: append `appends` items to an array of capacity 1 that doubles when full and
  return the total elements copied during growth; ValueError if appends < 0
- expected_comparisons: average comparisons of a successful linear search when every one of n
  positions is equally likely; ValueError if n < 1

Examples: search_with_count([7, 8, 9], 9) -> (2, 3); pair_comparisons([1, 2, 3, 4]) -> 6;
halving_steps(8) -> 3; branching_calls(3) -> 5; doubling_copies(5) -> 7
Edge cases: empty input, target absent (worst case), n = 1.

Run the tests:
    uv run pytest tests/dsa/d01/test_d01_l01_operation_counts.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d01_complexity_python.d01_l01_operation_counts
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D01.L01 1
"""

from collections.abc import Sequence


def first_item(values: Sequence[int]) -> tuple[int | None, int]:
    """Return the first value and how many elements were read."""
    # TODO: does the work depend on the length?
    raise NotImplementedError("D01.L01 first_item: not implemented yet")


def search_with_count(values: Sequence[int], target: int) -> tuple[int, int]:
    """Return the first index of `target` (or -1) and the comparisons made."""
    # TODO: count one comparison per element inspected, and stop at the first match
    raise NotImplementedError("D01.L01 search_with_count: not implemented yet")


def pair_comparisons(values: Sequence[int]) -> int:
    """Visit every unordered pair once and return the number of pairs."""
    # TODO: the inner loop starts after the outer index
    raise NotImplementedError("D01.L01 pair_comparisons: not implemented yet")


def halving_steps(n: int) -> int:
    """Return how many floor-halvings take `n` down to 1."""
    # TODO: validate, then loop with //
    raise NotImplementedError("D01.L01 halving_steps: not implemented yet")


def branching_calls(n: int) -> int:
    """Return the number of calls in the two-branch recursion of size `n`."""
    # TODO: one call plus the calls of both children
    raise NotImplementedError("D01.L01 branching_calls: not implemented yet")


def doubling_copies(appends: int) -> int:
    """Return the elements copied while a doubling array receives `appends` items."""
    # TODO: track size and capacity; a resize copies every current item
    raise NotImplementedError("D01.L01 doubling_copies: not implemented yet")


def expected_comparisons(n: int) -> float:
    """Return the average comparisons of a successful linear search over `n` positions."""
    # TODO: sum the cost of each position and divide by the number of positions
    raise NotImplementedError("D01.L01 expected_comparisons: not implemented yet")


if __name__ == "__main__":
    print(search_with_count([7, 8, 9], 9), pair_comparisons([1, 2, 3, 4]), branching_calls(10))
