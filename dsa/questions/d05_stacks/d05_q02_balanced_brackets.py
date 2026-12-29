"""D05.Q02: Balanced bracket sequences

Level: Intermediate   Estimated time: 20 minutes   Priority: A
Prerequisites: D05.L01
Concept note: dsa/concepts/d05_stacks.md

Objective: match the most recent unclosed opener with each closer.

Contract: brackets are (), [] and {}. Return True when every opener is closed by the matching
closer in the right order. All other characters are ignored.
Examples: "([]{})" -> True; "([)]" -> False; "f(a[0])" -> True
Edge cases: empty text is balanced; a lone closer; unclosed openers at the end.
Complexity target: O(n) time, O(n) space.

Run the tests:
    uv run pytest tests/dsa/d05/test_d05_q02_balanced_brackets.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d05_stacks.d05_q02_balanced_brackets
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D05.Q02 1
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text: str) -> bool:
    """Return True if the brackets in `text` are properly nested."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D05.Q02 is_balanced: not implemented yet")


if __name__ == "__main__":
    print(is_balanced("([]{})"), is_balanced("([)]"))
