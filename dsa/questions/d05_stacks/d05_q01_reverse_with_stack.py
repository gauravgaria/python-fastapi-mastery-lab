"""D05.Q01: Reverse text using an explicit stack

Level: Beginner   Estimated time: 10 minutes   Priority: B
Prerequisites: D05.L01
Concept note: dsa/concepts/d05_stacks.md

Objective: see how a stack reverses order. C01 (coding_problems/questions/c01_reverse_string.py)
solves the same task with any technique; this variant requires a stack.

Contract: return the characters of `text` in reverse order using push and pop. Do not use
slicing, reversed or reverse.
Examples: "abc" -> "cba"; "" -> ""
Edge cases: empty string, one character, spaces and repeated characters.
Complexity target: O(n) time, O(n) space.

Run the tests:
    uv run pytest tests/dsa/d05/test_d05_q01_reverse_with_stack.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d05_stacks.d05_q01_reverse_with_stack
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D05.Q01 1
"""


def reverse_with_stack(text: str) -> str:
    """Reverse `text` with an explicit stack."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D05.Q01 reverse_with_stack: not implemented yet")


if __name__ == "__main__":
    print(reverse_with_stack("interview"))
