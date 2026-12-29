"""C17: Run-length string compression

Difficulty: Intermediate   Estimated time: 15 minutes
Concepts: itertools.groupby, string building

Replace every run of a repeated character with the character followed by the run length.

Contract: the count is always written, even when it is 1, and may have several digits. The
empty string stays empty. Raise ValueError if the input contains a digit, because the output
would be ambiguous.
Examples: "aaabcc" -> "a3b1c2", "aA" -> "a1A1", "a1" -> ValueError

Run the tests:
    uv run pytest tests/coding_problems/test_c17_run_length_encoding.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c17_run_length_encoding
"""


def compress(text: str) -> str:
    """Return the run-length encoding of `text`."""
    # TODO: walk the consecutive runs and collect the pieces in a list
    raise NotImplementedError("C17 compress: not implemented yet")


if __name__ == "__main__":
    print(compress("aaabcc"))
