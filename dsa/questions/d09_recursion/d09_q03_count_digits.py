"""D09.Q03: Count the digits of an integer

Level: Beginner   Estimated time: 15 minutes   Priority: B
Prerequisites: D09.L01
Concept note: dsa/concepts/d09_recursion.md

Objective: shrink a number with integer division until the base case.

Contract: return the number of decimal digits. 0 has one digit; the sign of a negative number
is not a digit. Use recursion; do not convert to a string and do not use len or math.log.
Examples: 0 -> 1; 7 -> 1; -1234 -> 4
Edge cases: zero, negative numbers, powers of ten, very large integers (100 digits).
Complexity target: O(d) time and stack space for d digits.

Run the tests:
    uv run pytest tests/dsa/d09/test_d09_q03_count_digits.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d09_recursion.d09_q03_count_digits
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D09.Q03 1
"""


def count_digits(number: int) -> int:
    """Return how many decimal digits `number` has."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D09.Q03 count_digits: not implemented yet")


if __name__ == "__main__":
    print(count_digits(-1234))
