"""D11.Q02: Start positions of anagram windows

Level: Intermediate   Estimated time: 30 minutes   Priority: B
Prerequisites: D11.Q01, D10.L02
Concept note: dsa/concepts/d11_sliding_window.md

Objective: maintain character counts of a sliding window.

Contract: return, in increasing order, every start index of a substring of `text` that is a
rearrangement of `pattern`. Case matters. An empty pattern raises ValueError; a pattern longer
than the text gives []. Do not sort.
Examples: ("cbaebabacd", "abc") -> [0, 6]; ("abab", "ab") -> [0, 1, 2]
Edge cases: repeated letters in the pattern, window as long as the text, no match.
Complexity target: O(n + m) time, O(k) space for k distinct characters.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q02_anagram_windows.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q02_anagram_windows
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q02 1
"""

from collections import Counter


def find_anagram_windows(text: str, pattern: str) -> list[int]:
    """Return the start indexes of substrings that rearrange `pattern`."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D11.Q02 find_anagram_windows: not implemented yet")


if __name__ == "__main__":
    print(find_anagram_windows("cbaebabacd", "abc"))
