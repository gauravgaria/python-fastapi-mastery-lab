"""C16: Armstrong numbers (reference solution)

Approach: convert to text to get digits and their count.

Alternatives: repeated divmod(number, 10) avoids the string.

Complexity: O(d) per number for d digits; O(limit * d) for the list.

Run the tests:
    uv run pytest tests/coding_problems/test_c16_armstrong.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c16_armstrong
"""


def is_armstrong(number: int) -> bool:
    """Return True if `number` is an Armstrong number."""
    if number < 0:
        return False
    digits = str(number)
    return number == sum(int(digit) ** len(digits) for digit in digits)


def armstrong_numbers(limit: int) -> list[int]:
    """Return all Armstrong numbers in [0, limit]."""
    return [number for number in range(limit + 1) if is_armstrong(number)]


if __name__ == "__main__":
    print(armstrong_numbers(500))
