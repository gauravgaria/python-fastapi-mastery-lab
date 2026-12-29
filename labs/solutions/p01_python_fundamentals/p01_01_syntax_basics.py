"""P01.01: Syntax, strings, slicing, loops and comprehensions (reference solution)

Concept: Python is indentation-scoped and dynamically typed. A name is bound to an object on
assignment; there are no declarations. Sequences (str, list, tuple) share one indexing and
slicing protocol: `seq[start:stop:step]`, stop excluded, negative indexes counting from the end,
and out-of-range slice bounds silently clamped (indexing out of range still raises IndexError).

Java/Spring comparison: a comprehension replaces most `stream().filter().map().toList()` chains.
`str` is immutable like `String`, and `"".join(parts)` plays the role of `StringBuilder`.
Unlike Java, `==` compares string values.

Common mistakes: `text[-0:]` returns everything; `split(" ")` keeps empty strings between
repeated spaces while `split()` does not; building strings with `+=` in a loop.

Production note: parsers for external input should skip or report bad lines deliberately
instead of crashing the whole batch.

Complexity: every function is O(n) time in the input size; extra space is O(n) for the results.

Run the tests:
    uv run pytest tests/labs/p01/test_p01_01_syntax_basics.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p01_python_fundamentals.p01_01_syntax_basics
"""


def describe_number(number: int) -> str:
    """Classify an integer.

    Args:
        number: any integer.

    Returns:
        "negative" if below zero, "zero" for 0, otherwise "even" or "odd".

    Examples:
        describe_number(-3) -> "negative"
        describe_number(8)  -> "even"
    """
    # Order matters: negative and zero are decided before parity.
    if number < 0:
        return "negative"
    if number == 0:
        return "zero"
    return "even" if number % 2 == 0 else "odd"


def mask_account(account: str, visible: int = 4) -> str:
    """Mask every character except the last `visible` ones with "*".

    Args:
        account: the text to mask.
        visible: number of trailing characters to keep; must not be negative.

    Returns:
        A string of the same length as `account`.

    Raises:
        ValueError: if `visible` is negative.

    Examples:
        mask_account("12345678")    -> "****5678"
        mask_account("12345678", 0) -> "********"
        mask_account("12", 4)       -> "12"
    """
    if visible < 0:
        raise ValueError("visible must not be negative")
    # Computing the boundary from the front avoids the `-0` slicing trap.
    hidden = max(len(account) - visible, 0)
    return "*" * hidden + account[hidden:]


def initials(full_name: str) -> str:
    """Return the upper-cased first letter of every word.

    Args:
        full_name: words separated by any amount of whitespace.

    Examples:
        initials("ada  lovelace") -> "AL"
        initials("   ")           -> ""
    """
    return "".join(word[0].upper() for word in full_name.split())


def squares_of_evens(numbers: list[int]) -> list[int]:
    """Return the squares of the even numbers, preserving order.

    The input list must not be modified.

    Examples:
        squares_of_evens([1, 2, 3, 4]) -> [4, 16]
        squares_of_evens([])           -> []
    """
    return [n * n for n in numbers if n % 2 == 0]


def summarize_log_lines(lines: list[str]) -> dict[str, int]:
    """Count log lines per severity level.

    A well-formed line looks like "LEVEL: message". The level is the text before the first
    ":", stripped and upper-cased. Lines without ":" or with an empty level are ignored.

    Args:
        lines: raw log lines.

    Returns:
        A dict mapping level to count. Levels that never occur are absent.

    Example:
        summarize_log_lines(["info: up", "ERROR: db: down", "Info: ok", "noise", ""])
        -> {"INFO": 2, "ERROR": 1}
    """
    counts: dict[str, int] = {}
    for line in lines:
        level, separator, _ = line.partition(":")  # splits on the first ":" only
        level = level.strip().upper()
        if separator and level:
            counts[level] = counts.get(level, 0) + 1
    return counts


if __name__ == "__main__":
    print(mask_account("4111111111111111"))
    print(summarize_log_lines(["info: started", "error: timeout"]))
