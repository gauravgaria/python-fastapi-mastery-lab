"""C16: Armstrong numbers

Difficulty: Beginner   Estimated time: 10 minutes
Concepts: digits, powers, comprehensions

An Armstrong number equals the sum of its digits, each raised to the number of digits
(153 = 1**3 + 5**3 + 3**3).

Contract: is_armstrong(number) is False for negatives; 0..9 are Armstrong numbers.
armstrong_numbers(limit) lists all of them from 0 to `limit` inclusive, ascending.
Examples: 153 -> True, 154 -> False, limit 200 -> [0, 1, ..., 9, 153]

Run the tests:
    uv run pytest tests/coding_problems/test_c16_armstrong.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c16_armstrong
"""


def is_armstrong(number: int) -> bool:
    """Return True if `number` is an Armstrong number."""
    # TODO: str() gives you the digits
    raise NotImplementedError("C16 is_armstrong: not implemented yet")


def armstrong_numbers(limit: int) -> list[int]:
    """Return all Armstrong numbers in [0, limit]."""
    # TODO: reuse is_armstrong
    raise NotImplementedError("C16 armstrong_numbers: not implemented yet")


if __name__ == "__main__":
    print(armstrong_numbers(500))
