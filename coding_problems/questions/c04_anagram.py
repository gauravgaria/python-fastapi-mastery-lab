"""C04: Anagram

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: collections.Counter, sorting

Decide whether two strings use exactly the same characters.

Contract: ignore case and whitespace; every other character, including punctuation and digits,
counts, with multiplicity. Two empty strings are anagrams.
Examples: ("Dormitory", "dirty room") -> True, ("aab", "abb") -> False

Run the tests:
    uv run pytest tests/coding_problems/test_c04_anagram.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c04_anagram
"""


def are_anagrams(first: str, second: str) -> bool:
    """Return True if the two strings are anagrams under the rules above."""
    # TODO: count characters (look in the collections module) after normalising
    raise NotImplementedError("C04 are_anagrams: not implemented yet")


if __name__ == "__main__":
    print(are_anagrams("Dormitory", "dirty room"))
