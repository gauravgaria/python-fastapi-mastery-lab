"""D11.Q10: Longest subarray with equal zeros and ones (reference solution)

Idea: count +1 for a one and -1 for a zero. A range is balanced when the running balance is the
same before and after it. Store only the **first** position of each balance, which gives the
longest range. The balance 0 is first seen "before index 0", recorded as -1.

Brute force: test every range, O(n^2).
Complexity: O(n) time and space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q10_longest_balanced_binary.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q10_longest_balanced_binary
"""

from collections.abc import Sequence


def longest_balanced_binary(values: Sequence[int]) -> int:
    """Return the length of the longest range with equal zeros and ones."""
    first_seen = {0: -1}
    balance = longest = 0
    for index, value in enumerate(values):
        if value not in (0, 1):
            raise ValueError("values must be 0 or 1")
        balance += 1 if value else -1
        longest = max(longest, index - first_seen.setdefault(balance, index))
    return longest


def _brute_force(values: Sequence[int]) -> int:
    return max(
        (
            end - start
            for start in range(len(values))
            for end in range(start + 2, len(values) + 1, 2)
            if 2 * sum(values[start:end]) == end - start
        ),
        default=0,
    )


if __name__ == "__main__":
    print(longest_balanced_binary([0, 0, 1, 0, 1, 1]))
