"""D03.Q01: Count vowels and consonants

Level: Beginner   Estimated time: 25 minutes   Priority: A
Prerequisites: D03.L01
Concept note: dsa/concepts/d03_strings.md

Objective: classify characters under an explicit alphabet policy. This extends C03
(coding_problems/questions/c03_count_vowels.py), which counts vowels only.

Contract: return (vowels, consonants). Only the 26 English letters count, in either case. The
vowels are a, e, i, o, u; "y" is a consonant. Digits, spaces, punctuation and non-English
letters (for example "é" or "ß") are ignored.
Examples: "Hello, World!" -> (3, 7); "rhythm 42" -> (0, 6)
Edge cases: empty string gives (0, 0), digits only, accented and non-Latin letters.
Complexity target: O(n) time, O(1) extra space.

Run the tests:
    uv run pytest tests/dsa/d03/test_d03_q01_vowels_and_consonants.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d03_strings.d03_q01_vowels_and_consonants
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D03.Q01 1
"""

from string import ascii_letters

VOWELS = frozenset("aeiou")


def count_vowels_and_consonants(text: str) -> tuple[int, int]:
    """Return how many English vowels and consonants `text` contains."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D03.Q01 count_vowels_and_consonants: not implemented yet")


if __name__ == "__main__":
    print(count_vowels_and_consonants("Hello, World!"))
