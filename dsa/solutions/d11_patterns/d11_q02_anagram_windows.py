"""D11.Q02: Start positions of anagram windows (reference solution)

Invariant: `window` counts exactly the last len(pattern) characters. Add the entering
character, remove the leaving one, then compare with the pattern's counts.

Deleting a count that drops to zero keeps the two mappings comparable and small.
Brute force: sort every window and compare, O(n * m log m).

Complexity: O(n * k) in the worst case for the comparison, where k is the number of distinct
pattern characters (at most the alphabet size, so effectively linear); O(k) space.
Java comparison: an int[26] per side when the alphabet is fixed.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q02_anagram_windows.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q02_anagram_windows
"""

from collections import Counter


def find_anagram_windows(text: str, pattern: str) -> list[int]:
    """Return the start indexes of substrings that rearrange `pattern`."""
    if not pattern:
        raise ValueError("pattern must not be empty")
    wanted, window = Counter(pattern), Counter()
    starts = []
    for end, char in enumerate(text):
        window[char] += 1
        start = end - len(pattern) + 1
        if start < 0:
            continue
        if window == wanted:
            starts.append(start)
        leaving = text[start]
        window[leaving] -= 1
        if not window[leaving]:
            del window[leaving]
    return starts


def _brute_force(text: str, pattern: str) -> list[int]:
    wanted, size = sorted(pattern), len(pattern)
    return [i for i in range(len(text) - size + 1) if sorted(text[i : i + size]) == wanted]


if __name__ == "__main__":
    print(find_anagram_windows("cbaebabacd", "abc"))
