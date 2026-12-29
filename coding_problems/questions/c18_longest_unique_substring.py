"""C18: Longest substring without repeating characters

Difficulty: Advanced   Estimated time: 25 minutes
Concepts: sliding window, dict of last positions

Return the longest contiguous part of `text` in which no character repeats.

Contract: case matters and every character counts. If several have the greatest length, return
the one that starts first. The empty string gives "". Aim for O(n).
Examples: "abcabcbb" -> "abc", "bbbb" -> "b", "pwwkew" -> "wke"

Run the tests:
    uv run pytest tests/coding_problems/test_c18_longest_unique_substring.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c18_longest_unique_substring
"""


def longest_unique_substring(text: str) -> str:
    """Return the first longest substring with no repeated character."""
    # TODO: grow the window to the right and move its start only forwards
    raise NotImplementedError("C18 longest_unique_substring: not implemented yet")


if __name__ == "__main__":
    print(longest_unique_substring("pwwkew"))
