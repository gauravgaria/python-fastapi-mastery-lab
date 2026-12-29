"""D11.Q13: Isomorphic strings

Level: Beginner   Estimated time: 15 minutes   Priority: B
Prerequisites: D10.L02
Concept note: dsa/concepts/d11_hashing.md

Objective: maintain a one-to-one mapping in both directions.

Contract: return True if the characters of `first` can be replaced, each by one character and
no two by the same one, so that it becomes `second`. A character may map to itself.
Examples: ("egg", "add") -> True; ("foo", "bar") -> False; ("ab", "aa") -> False
Edge cases: empty strings, different lengths, two characters mapping to one.
Complexity target: O(n) time, O(k) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q13_isomorphic_strings.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q13_isomorphic_strings
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q13 1
"""


def is_isomorphic(first: str, second: str) -> bool:
    """Return True if a one-to-one character mapping turns `first` into `second`."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D11.Q13 is_isomorphic: not implemented yet")


if __name__ == "__main__":
    print(is_isomorphic("egg", "add"), is_isomorphic("ab", "aa"))
