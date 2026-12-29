"""D01.L01: Counting operations and growth rates (reference solution)

Idea: count the dominant operation and see how the count grows when the input doubles.
- best case of linear search: 1 comparison, Omega(1); worst case: n, O(n); average for a
  successful search: (n + 1) / 2, still Theta(n).
- halving: k steps cover 2^k items, so k = floor(log2 n).
- all pairs: n(n-1)/2, Theta(n^2). Doubling n roughly quadruples the count.
- branching recursion: C(n) = 1 + C(n-1) + C(n-2), exponential. Its recursion depth is only n,
  so auxiliary space is O(n) although time is exponential.
- doubling array: copies are 1 + 2 + 4 + ... < 2n, so one append is amortized O(1) even though
  a single append can cost O(n).

Auxiliary space is memory beyond the input; total space includes the input. All functions here
use O(1) auxiliary space except branching_calls, which uses O(n) stack.

Why it matters for ML pipelines: an all-pairs similarity step over n embeddings is Theta(n^2);
ten times more documents costs about a hundred times more, which is why vector indexes exist.

Java comparison: the analysis is identical; CPython has a higher constant cost per operation.

Run the tests:
    uv run pytest tests/dsa/d01/test_d01_l01_operation_counts.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d01_complexity_python.d01_l01_operation_counts
"""

from collections.abc import Sequence


def first_item(values: Sequence[int]) -> tuple[int | None, int]:
    """Return the first value and how many elements were read."""
    if len(values) == 0:
        return None, 0
    return values[0], 1


def search_with_count(values: Sequence[int], target: int) -> tuple[int, int]:
    """Return the first index of `target` (or -1) and the comparisons made."""
    comparisons = 0
    for index, value in enumerate(values):
        comparisons += 1
        if value == target:
            return index, comparisons
    return -1, comparisons


def pair_comparisons(values: Sequence[int]) -> int:
    """Visit every unordered pair once and return the number of pairs."""
    count = 0
    for first in range(len(values)):
        for _second in range(first + 1, len(values)):
            count += 1
    return count


def halving_steps(n: int) -> int:
    """Return how many floor-halvings take `n` down to 1."""
    if n < 1:
        raise ValueError("n must be at least 1")
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps


def branching_calls(n: int) -> int:
    """Return the number of calls in the two-branch recursion of size `n`."""
    if n < 0:
        raise ValueError("n must not be negative")
    if n <= 1:
        return 1
    return 1 + branching_calls(n - 1) + branching_calls(n - 2)


def doubling_copies(appends: int) -> int:
    """Return the elements copied while a doubling array receives `appends` items."""
    if appends < 0:
        raise ValueError("appends must not be negative")
    capacity, copies = 1, 0
    for size in range(appends):
        if size == capacity:
            copies += size
            capacity *= 2
    return copies


def expected_comparisons(n: int) -> float:
    """Return the average comparisons of a successful linear search over `n` positions."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return (n + 1) / 2


if __name__ == "__main__":
    print(search_with_count([7, 8, 9], 9), pair_comparisons([1, 2, 3, 4]), branching_calls(10))
