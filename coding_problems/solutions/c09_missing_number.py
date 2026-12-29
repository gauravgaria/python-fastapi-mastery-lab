"""C09: Missing number (reference solution)

Approach: the expected total is n(n + 1) / 2; the difference is the missing value.

Alternatives: XOR of all indexes and values (no overflow concern in other languages; Python
ints never overflow); set difference.

The validation builds a set, so this version uses O(n) space; without validation the sum needs
only O(1).
Complexity: O(n) time.

Run the tests:
    uv run pytest tests/coding_problems/test_c09_missing_number.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c09_missing_number
"""

from collections.abc import Sequence


def missing_number(numbers: Sequence[int]) -> int:
    """Return the value of 0..len(numbers) that is not present."""
    size = len(numbers)
    if len(set(numbers)) != size or any(not 0 <= number <= size for number in numbers):
        raise ValueError("numbers must be distinct values from 0..n")
    return size * (size + 1) // 2 - sum(numbers)


if __name__ == "__main__":
    print(missing_number([3, 0, 1]))
