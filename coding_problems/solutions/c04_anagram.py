"""C04: Anagram (reference solution)

Approach: compare character counts.

Alternatives: sorted(a) == sorted(b), shorter but O(n log n).

Edge cases: repeated letters, different lengths after removing spaces.
Complexity: O(n + m) time, O(k) space for k distinct characters.

Run the tests:
    uv run pytest tests/coding_problems/test_c04_anagram.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c04_anagram
"""

from collections import Counter


def are_anagrams(first: str, second: str) -> bool:
    """Return True if the two strings are anagrams under the rules above."""

    def counts(text: str) -> Counter[str]:
        return Counter(char for char in text.casefold() if not char.isspace())

    return counts(first) == counts(second)


if __name__ == "__main__":
    print(are_anagrams("Dormitory", "dirty room"))
