"""C11: Second-largest distinct element (reference solution)

Approach: one pass keeping the best two distinct values.

Alternatives: sorted(set(numbers))[-2] is the clearest and O(n log n); heapq.nlargest on a
set also works.

Edge cases: negatives (do not initialise with 0), repeated maximum.
Complexity: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/coding_problems/test_c11_second_largest.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c11_second_largest
"""

from collections.abc import Iterable


def second_largest(numbers: Iterable[int]) -> int:
    """Return the second-largest distinct value."""
    largest: int | None = None
    second: int | None = None
    for number in numbers:
        if largest is None or number > largest:
            largest, second = number, largest
        elif number != largest and (second is None or number > second):
            second = number
    if second is None:
        raise ValueError("at least two distinct values are required")
    return second


if __name__ == "__main__":
    print(second_largest([5, 1, 5, 3]))
