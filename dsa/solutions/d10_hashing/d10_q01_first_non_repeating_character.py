"""D10.Q01: First non-repeating character (reference solution)

Idea: count every character, then scan the text again in order and return the first with count
1. The second pass is over the text, so "first" means first in the input.

Brute force: for each character call text.count, O(n^2).

Complexity: O(n) time, O(k) space for k distinct characters.
Java comparison: a LinkedHashMap of counts; Python dicts already keep insertion order.

Run the tests:
    uv run pytest tests/dsa/d10/test_d10_q01_first_non_repeating_character.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d10_hashing.d10_q01_first_non_repeating_character
"""

from collections import Counter


def first_non_repeating(text: str) -> str | None:
    """Return the first character that appears once, or None."""
    counts = Counter(text)
    return next((char for char in text if counts[char] == 1), None)


def _brute_force(text: str) -> str | None:
    return next((char for char in text if text.count(char) == 1), None)


if __name__ == "__main__":
    print(first_non_repeating("swiss"))
