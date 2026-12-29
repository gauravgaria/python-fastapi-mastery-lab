"""D10.Q01: First non-repeating character

Level: Beginner   Estimated time: 15 minutes   Priority: A
Prerequisites: D10.L02
Concept note: dsa/concepts/d10_hashing.md

Objective: use a frequency table and a second pass.

Contract: return the first character of `text` that occurs exactly once, or None if there is
none. Case matters and every character counts, including spaces. Character frequency on its
own is C08 (coding_problems/questions/c08_frequency_map.py).
Examples: "swiss" -> "w"; "aabb" -> None; "" -> None
Edge cases: empty string, all repeated, the only unique character at the end, spaces.
Complexity target: O(n) time.

Run the tests:
    uv run pytest tests/dsa/d10/test_d10_q01_first_non_repeating_character.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d10_hashing.d10_q01_first_non_repeating_character
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D10.Q01 1
"""

from collections import Counter


def first_non_repeating(text: str) -> str | None:
    """Return the first character that appears once, or None."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D10.Q01 first_non_repeating: not implemented yet")


if __name__ == "__main__":
    print(first_non_repeating("swiss"))
