"""D03.L01: Immutability, indexing, splitting and safe building

Level: Beginner   Estimated time: 35 minutes   Priority: A
Prerequisites: D01.L01, P01.01
Concept note: dsa/concepts/d03_strings.md

Objective: work with immutable text: normalise, look up characters, compare, split and build.
String basics are practised in P01.01; this lab adds the policies interview problems rely on.

Contract:
- normalize: apply Unicode NFKC, casefold, trim and collapse every whitespace run to one space
- positions: all indexes of `char`; ValueError unless `char` has length 1
- compare: -1, 0 or 1 by lexicographic (code point) order
- split_fields: split on "," and strip each field; a blank line gives []
- replace_at: a new string with the character at `index` replaced; IndexError unless
  0 <= index < len(text); ValueError unless `char` has length 1
- initials: upper-case first letters of each word, for example "ada king lovelace" -> "AKL"

Examples: normalize("  Hello\t WORLD ") -> "hello world"; compare("Z", "a") -> -1
Edge cases: empty string, only whitespace, accented text, capital letters sorting first.

Run the tests:
    uv run pytest tests/dsa/d03/test_d03_l01_string_operations.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d03_strings.d03_l01_string_operations
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D03.L01 1
"""

import unicodedata


def normalize(text: str) -> str:
    """Return a canonical form of `text` for comparisons."""
    # TODO: unicodedata.normalize, str.casefold, str.split with no argument
    raise NotImplementedError("D03.L01 normalize: not implemented yet")


def positions(text: str, char: str) -> list[int]:
    """Return every index where `char` occurs."""
    # TODO: enumerate inside a comprehension
    raise NotImplementedError("D03.L01 positions: not implemented yet")


def compare(first: str, second: str) -> int:
    """Return -1, 0 or 1 by lexicographic order."""
    # TODO: two comparisons are enough; booleans subtract
    raise NotImplementedError("D03.L01 compare: not implemented yet")


def split_fields(line: str) -> list[str]:
    """Split a comma separated line into stripped fields."""
    # TODO: decide the blank line case before splitting
    raise NotImplementedError("D03.L01 split_fields: not implemented yet")


def replace_at(text: str, index: int, char: str) -> str:
    """Return a copy of `text` with one character replaced."""
    # TODO: strings do not support item assignment; join slices
    raise NotImplementedError("D03.L01 replace_at: not implemented yet")


def initials(full_name: str) -> str:
    """Return the upper-case first letter of every word."""
    # TODO: join a generator
    raise NotImplementedError("D03.L01 initials: not implemented yet")


if __name__ == "__main__":
    print(normalize("  Hello\t WORLD "), initials("ada king lovelace"))
