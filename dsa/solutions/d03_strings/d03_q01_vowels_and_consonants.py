"""D03.Q01: Count vowels and consonants (reference solution)

Idea: filter to the alphabet first, then split into the two classes. `str.isalpha` is true for
"é" and many other scripts, so test membership in string.ascii_letters instead.

Watch out: "İ".lower() is two characters, so lower-casing before filtering can leak a plain "i"
into the count. Filter on the original character, then lower-case it.

Complexity: O(n) time, O(1) extra space. Set membership is O(1) on average.
Java comparison: Character.isLetter has the same Unicode surprise as isalpha.

Run the tests:
    uv run pytest tests/dsa/d03/test_d03_q01_vowels_and_consonants.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d03_strings.d03_q01_vowels_and_consonants
"""

from string import ascii_letters

VOWELS = frozenset("aeiou")


def count_vowels_and_consonants(text: str) -> tuple[int, int]:
    """Return how many English vowels and consonants `text` contains."""
    letters = vowels = 0
    for char in text:
        if char in ascii_letters:
            letters += 1
            vowels += char.lower() in VOWELS
    return vowels, letters - vowels


if __name__ == "__main__":
    print(count_vowels_and_consonants("Hello, World!"))
