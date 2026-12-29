"""D09.Q04: Recursive exponentiation and squaring

Level: Intermediate   Estimated time: 15 minutes   Priority: B
Prerequisites: D09.L01
Concept note: dsa/concepts/d09_recursion.md

Objective: reduce the depth from O(n) to O(log n) by reusing a half result.

Contract: `exponent` is any integer.
- power: one multiplication per step of the exponent
- fast_power: exponentiation by squaring, O(log |exponent|) multiplications
For a negative exponent return 1 / result of the positive exponent; base 0 with a negative
exponent raises ZeroDivisionError. base ** 0 is 1, including 0 ** 0. Both must recurse and
must not use ** or pow.
Examples: (2, 10) -> 1024; (2, -2) -> 0.25; (5, 0) -> 1
Edge cases: zero base, zero exponent, negative base with odd and even exponent.

Run the tests:
    uv run pytest tests/dsa/d09/test_d09_q04_power.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d09_recursion.d09_q04_power
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D09.Q04 1
"""


def power(base: float, exponent: int) -> float:
    """Return base to the exponent with linear recursion."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D09.Q04 power: not implemented yet")


def fast_power(base: float, exponent: int) -> float:
    """Return base to the exponent by repeated squaring."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D09.Q04 fast_power: not implemented yet")


if __name__ == "__main__":
    print(power(2, 10), fast_power(2, -2))
