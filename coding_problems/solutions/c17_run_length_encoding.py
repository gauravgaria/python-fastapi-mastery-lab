"""C17: Run-length string compression (reference solution)

Approach: itertools.groupby yields consecutive runs; join the pieces once.

Alternatives: a loop with a counter (remember to flush the last run). Real compressors keep
the original when encoding would make it longer.

Complexity: O(n) time, O(n) space.

Run the tests:
    uv run pytest tests/coding_problems/test_c17_run_length_encoding.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c17_run_length_encoding
"""

from itertools import groupby


def compress(text: str) -> str:
    """Return the run-length encoding of `text`."""
    if any(char.isdigit() for char in text):
        raise ValueError("digits would make the encoding ambiguous")
    return "".join(f"{char}{sum(1 for _ in run)}" for char, run in groupby(text))


if __name__ == "__main__":
    print(compress("aaabcc"))
