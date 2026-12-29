"""C03: Count vowels (reference solution)

Approach: test each lower-cased character against a set and sum the booleans (True is 1).

Alternatives: collections.Counter over the text, then add the five vowel counts.

Complexity: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/coding_problems/test_c03_count_vowels.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c03_count_vowels
"""

VOWELS = frozenset("aeiou")


def count_vowels(text: str) -> int:
    """Return the number of vowels in `text`."""
    return sum(char in VOWELS for char in text.lower())


if __name__ == "__main__":
    print(count_vowels("Programming"))
