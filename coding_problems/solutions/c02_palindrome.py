"""C02: Palindrome (reference solution)

Approach: keep alphanumeric characters, case-folded, and compare with the reverse.

Alternatives: two indexes moving inwards, which uses O(1) extra space and can stop early.
`casefold()` handles more languages than `lower()`.

Edge cases: punctuation only, digits, single character.
Complexity: O(n) time, O(n) space.

Run the tests:
    uv run pytest tests/coding_problems/test_c02_palindrome.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c02_palindrome
"""


def is_palindrome(text: str) -> bool:
    """Return True if `text` is a palindrome under the rules above."""
    cleaned = [char for char in text.casefold() if char.isalnum()]
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))
