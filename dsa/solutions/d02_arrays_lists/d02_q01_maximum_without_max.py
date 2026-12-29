"""D02.Q01: Largest value without the built-in max (reference solution)

Invariant: after looking at the first k items, `best` is the largest of those k. Starting with
the first item (not 0) keeps the invariant true for all-negative input.

Dry run [3, 9, 2]: best=3, then 9 > 3 so best=9, then 2 keeps best=9.

Complexity: O(n) time, O(1) extra space. Every element must be read, so this is optimal.

Java comparison: the same loop as over an int[]; in real code use the built-in max.
Use in practice: picking the highest-scoring candidate, the "argmax" step after a model scores
several options.

Run the tests:
    uv run pytest tests/dsa/d02/test_d02_q01_maximum_without_max.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d02_arrays_lists.d02_q01_maximum_without_max
"""

from collections.abc import Sequence


def find_max(values: Sequence[int]) -> int:
    """Return the largest value."""
    if len(values) == 0:
        raise ValueError("find_max of an empty sequence")
    best = values[0]
    for value in values:
        if value > best:
            best = value
    return best


if __name__ == "__main__":
    print(find_max([3, 9, 2]))
