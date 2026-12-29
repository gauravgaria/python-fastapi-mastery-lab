"""C02: Palindrome

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: str methods, comprehensions

Decide whether `text` reads the same forwards and backwards.

Contract: ignore case and every character that is not a letter or digit. A string with no
letters or digits is a palindrome.
Examples: "A man, a plan, a canal: Panama" -> True, "python" -> False, "" -> True

Run the tests:
    uv run pytest tests/coding_problems/test_c02_palindrome.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c02_palindrome
"""


def is_palindrome(text: str) -> bool:
    """Return True if `text` is a palindrome under the rules above."""
    # TODO: normalise first, then compare
    raise NotImplementedError("C02 is_palindrome: not implemented yet")


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))
