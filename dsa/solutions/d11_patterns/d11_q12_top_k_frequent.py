"""D11.Q12: The k most frequent items (reference solution)

    approach                    time            note
    count, sort everything      O(n + d log d)  simplest
    count, heapq.nsmallest      O(n + d log k)  best when k is small
    bucket by frequency         O(n + d)        needs sorting inside buckets for ties

The key (-count, item) orders by frequency first and name second, which makes the result
deterministic. Counter.most_common orders ties by first appearance, a different rule.

Java comparison: a HashMap and a PriorityQueue with a two-level comparator.
Use in practice: the most common error codes or search terms in a log window.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q12_top_k_frequent.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q12_top_k_frequent
"""

import heapq
from collections import Counter
from collections.abc import Sequence


def top_k_frequent(items: Sequence[str], k: int) -> list[str]:
    """Return the `k` most frequent items with alphabetical tie breaking."""
    if k < 0:
        raise ValueError("k must not be negative")
    counts = Counter(items)
    return heapq.nsmallest(k, counts, key=lambda item: (-counts[item], item))


def _brute_force(items: Sequence[str], k: int) -> list[str]:
    return sorted(set(items), key=lambda item: (-items.count(item), item))[:k]


if __name__ == "__main__":
    print(top_k_frequent(["b", "a", "b", "c", "a", "b"], 2))
