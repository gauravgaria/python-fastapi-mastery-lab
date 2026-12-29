"""D03.L01: Immutability, indexing, splitting and safe building (reference solution)

Idea: str is immutable, so every "change" builds a new string. Concatenating in a loop can cost
O(n^2) in general; collect the parts and call "".join once, which is O(total length).

casefold() is the right tool for case-insensitive comparison ("ß".casefold() == "ss"), and
NFKC makes visually identical text compare equal (a composed and a decomposed "é").
Comparison is by code point, so "Z" < "a".

Complexity: each function is O(n) time and at most O(n) space.

Java comparison: String is immutable in both; "".join is StringBuilder plus toString.
Use in practice: normalising text before building cache keys or deduplicating documents.

Run the tests:
    uv run pytest tests/dsa/d03/test_d03_l01_string_operations.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d03_strings.d03_l01_string_operations
"""

import unicodedata


def normalize(text: str) -> str:
    """Return a canonical form of `text` for comparisons."""
    canonical = unicodedata.normalize("NFKC", text).casefold()
    return " ".join(canonical.split())


def positions(text: str, char: str) -> list[int]:
    """Return every index where `char` occurs."""
    if len(char) != 1:
        raise ValueError("char must be a single character")
    return [index for index, current in enumerate(text) if current == char]


def compare(first: str, second: str) -> int:
    """Return -1, 0 or 1 by lexicographic order."""
    return (first > second) - (first < second)


def split_fields(line: str) -> list[str]:
    """Split a comma separated line into stripped fields."""
    if not line.strip():
        return []
    return [field.strip() for field in line.split(",")]


def replace_at(text: str, index: int, char: str) -> str:
    """Return a copy of `text` with one character replaced."""
    if len(char) != 1:
        raise ValueError("char must be a single character")
    if not 0 <= index < len(text):
        raise IndexError(f"index {index} out of range")
    return text[:index] + char + text[index + 1 :]


def initials(full_name: str) -> str:
    """Return the upper-case first letter of every word."""
    return "".join(word[0].upper() for word in full_name.split())


if __name__ == "__main__":
    print(normalize("  Hello\t WORLD "), initials("ada king lovelace"))
