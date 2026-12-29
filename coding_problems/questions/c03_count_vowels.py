"""C03: Count vowels

Difficulty: Beginner   Estimated time: 5 minutes
Concepts: iteration, set membership, sum

Count the vowels in `text`.

Contract: the vowels are a, e, i, o and u, in either case. "y" is not a vowel and accented
letters are not counted.
Examples: "Programming" -> 3, "rhythm" -> 0, "" -> 0

Run the tests:
    uv run pytest tests/coding_problems/test_c03_count_vowels.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c03_count_vowels
"""

VOWELS = frozenset("aeiou")


def count_vowels(text: str) -> int:
    """Return the number of vowels in `text`."""
    # TODO: sum over a generator expression
    raise NotImplementedError("C03 count_vowels: not implemented yet")


if __name__ == "__main__":
    print(count_vowels("Programming"))
