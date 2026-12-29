"""C01: Reverse a string (reference solution)

Approach: a slice with step -1 walks the string backwards.

Alternatives: "".join(reversed(text)); a loop that builds a list and joins it. Repeated `+=`
on a str can be quadratic.

Complexity: O(n) time, O(n) space (strings are immutable, so a copy is unavoidable).
Java comparison: new StringBuilder(text).reverse().

Run the tests:
    uv run pytest tests/coding_problems/test_c01_reverse_string.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c01_reverse_string
"""


def reverse_string(text: str) -> str:
    """Return `text` reversed."""
    return text[::-1]


if __name__ == "__main__":
    print(reverse_string("interview"))
