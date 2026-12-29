"""C18: Longest substring without repeating characters (reference solution)

Approach: a sliding window. Remember the last position of each character; when the current
one is already inside the window, move the start just past that position.

Alternatives: checking every substring is O(n^2) or worse.

Edge cases: "abba", where the start must never move backwards.
Complexity: O(n) time, O(k) space for k distinct characters.

Run the tests:
    uv run pytest tests/coding_problems/test_c18_longest_unique_substring.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c18_longest_unique_substring
"""


def longest_unique_substring(text: str) -> str:
    """Return the first longest substring with no repeated character."""
    last_seen: dict[str, int] = {}
    start = best_start = best_length = 0
    for index, char in enumerate(text):
        if last_seen.get(char, -1) >= start:
            start = last_seen[char] + 1
        last_seen[char] = index
        if index - start + 1 > best_length:  # strictly greater keeps the earliest
            best_start, best_length = start, index - start + 1
    return text[best_start : best_start + best_length]


if __name__ == "__main__":
    print(longest_unique_substring("pwwkew"))
