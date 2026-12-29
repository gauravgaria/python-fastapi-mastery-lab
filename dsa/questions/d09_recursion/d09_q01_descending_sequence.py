"""D09.Q01: Numbers from n down to 1

Level: Beginner   Estimated time: 15 minutes   Priority: B
Prerequisites: D09.L01
Concept note: dsa/concepts/d09_recursion.md

Objective: separate a pure recursive function from the code that prints.

Contract:
- descending_sequence(n): [n, n-1, ..., 1]; n = 0 gives []; n < 0 raises ValueError.
  Use recursion, not range
- print_descending(n): print the same numbers on one line separated by spaces (an empty line
  for 0)
Examples: 3 -> [3, 2, 1]; print_descending(3) prints "3 2 1"
Edge cases: 0, 1, negative input. Inputs stay below 500.
Complexity target: O(n) time and O(n) stack space.

Run the tests:
    uv run pytest tests/dsa/d09/test_d09_q01_descending_sequence.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d09_recursion.d09_q01_descending_sequence
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D09.Q01 1
"""


def descending_sequence(n: int) -> list[int]:
    """Return the numbers n, n-1, ..., 1."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D09.Q01 descending_sequence: not implemented yet")


def print_descending(n: int) -> None:
    """Print the sequence on one line."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D09.Q01 print_descending: not implemented yet")


if __name__ == "__main__":
    print_descending(5)
