"""D11.Q10: Longest subarray with equal zeros and ones

Level: Intermediate   Estimated time: 20 minutes   Priority: B
Prerequisites: D11.Q09
Concept note: dsa/concepts/d11_prefix_sums.md

Objective: encode a balance so that equal prefix values mark a balanced range.

Contract: `values` contains only 0 and 1 (otherwise ValueError). Return the length of the
longest contiguous part with as many zeros as ones; 0 if there is none.
Examples: [0, 1] -> 2; [0, 1, 0] -> 2; [0, 0, 1, 0, 1, 1] -> 6
Edge cases: empty input, only zeros, only ones, invalid values.
Complexity target: O(n) time, O(n) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q10_longest_balanced_binary.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q10_longest_balanced_binary
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q10 1
"""

from collections.abc import Sequence


def longest_balanced_binary(values: Sequence[int]) -> int:
    """Return the length of the longest range with equal zeros and ones."""
    # TODO: treat 0 as -1 and remember where each running balance first appeared
    raise NotImplementedError("D11.Q10 longest_balanced_binary: not implemented yet")


if __name__ == "__main__":
    print(longest_balanced_binary([0, 0, 1, 0, 1, 1]))
