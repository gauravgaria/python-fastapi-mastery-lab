"""D09.Q02: Sum of the first n positive integers

Level: Beginner   Estimated time: 15 minutes   Priority: B
Prerequisites: D09.L01
Concept note: dsa/concepts/d09_recursion.md

Objective: solve one problem three ways and compare their costs.

Contract: all three return 1 + 2 + ... + n, return 0 for n = 0 and raise ValueError for n < 0.
- sum_recursive: recursion, no loop
- sum_iterative: a loop
- sum_formula: constant time, integers only
Examples: 4 -> 10; 0 -> 0
Edge cases: zero, negative, a very large n for the formula (result must stay exact).

Run the tests:
    uv run pytest tests/dsa/d09/test_d09_q02_sum_first_n.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d09_recursion.d09_q02_sum_first_n
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D09.Q02 1
"""


def sum_recursive(n: int) -> int:
    """Return 1 + ... + n recursively."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D09.Q02 sum_recursive: not implemented yet")


def sum_iterative(n: int) -> int:
    """Return 1 + ... + n with a loop."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D09.Q02 sum_iterative: not implemented yet")


def sum_formula(n: int) -> int:
    """Return 1 + ... + n in constant time."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D09.Q02 sum_formula: not implemented yet")


if __name__ == "__main__":
    print(sum_recursive(4), sum_iterative(4), sum_formula(4))
