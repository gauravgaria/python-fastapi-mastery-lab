"""C15: Most frequent character (reference solution)

Approach: count, then take the maximum. max() returns the first maximal item and Counter
keeps first-appearance order, which gives the tie rule for free.

Alternatives: Counter(text).most_common(1)[0][0]; a manual dict.

Complexity: O(n) time, O(k) space.

Run the tests:
    uv run pytest tests/coding_problems/test_c15_most_frequent_char.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c15_most_frequent_char
"""

from collections import Counter


def most_frequent_char(text: str) -> str | None:
    """Return the most frequent character, or None."""
    if not text:
        return None
    counts = Counter(text)
    return max(counts, key=counts.__getitem__)


if __name__ == "__main__":
    print(most_frequent_char("hello"))
