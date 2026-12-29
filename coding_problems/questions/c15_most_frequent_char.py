"""C15: Most frequent character

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: Counter, max with key

Return the character that occurs most often.

Contract: every character counts, including spaces, and case matters. On a tie return the one
that appears first in `text`. Return None for the empty string.
Examples: "hello" -> "l", "abba" -> "a", "" -> None

Run the tests:
    uv run pytest tests/coding_problems/test_c15_most_frequent_char.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c15_most_frequent_char
"""


def most_frequent_char(text: str) -> str | None:
    """Return the most frequent character, or None."""
    # TODO: count, then pick the maximum with a key function
    raise NotImplementedError("C15 most_frequent_char: not implemented yet")


if __name__ == "__main__":
    print(most_frequent_char("hello"))
