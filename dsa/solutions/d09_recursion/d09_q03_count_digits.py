"""D09.Q03: Count the digits of an integer (reference solution)

Idea: a number below 10 has one digit; otherwise it has one more digit than number // 10.
Take abs first: floor division of negatives rounds towards minus infinity (-7 // 10 == -1).

math.log10 gives wrong answers near large powers of ten because floats round.

Complexity: O(d) divisions and frames. In real code len(str(abs(n))) is simplest.
Java comparison: -7 / 10 is 0 in Java and -1 with // in Python.

Run the tests:
    uv run pytest tests/dsa/d09/test_d09_q03_count_digits.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d09_recursion.d09_q03_count_digits
"""


def count_digits(number: int) -> int:
    """Return how many decimal digits `number` has."""
    number = abs(number)
    return 1 if number < 10 else 1 + count_digits(number // 10)


if __name__ == "__main__":
    print(count_digits(-1234))
