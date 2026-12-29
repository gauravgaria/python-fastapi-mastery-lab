"""C01: Reverse a string

Difficulty: Beginner   Estimated time: 5 minutes
Concepts: strings, slicing

Return the characters of `text` in reverse order.

Contract: `text` is any str, possibly empty. Characters are Unicode code points; combining
marks are not treated specially.
Examples: "abc" -> "cba", "" -> "", "a b" -> "b a"
Try it twice: once with a loop, once the idiomatic way.

Run the tests:
    uv run pytest tests/coding_problems/test_c01_reverse_string.py --target=questions -v
Run this file:
    uv run python -m coding_problems.questions.c01_reverse_string
"""


def reverse_string(text: str) -> str:
    """Return `text` reversed."""
    # TODO: a slice can have a negative step
    raise NotImplementedError("C01 reverse_string: not implemented yet")


if __name__ == "__main__":
    print(reverse_string("interview"))
