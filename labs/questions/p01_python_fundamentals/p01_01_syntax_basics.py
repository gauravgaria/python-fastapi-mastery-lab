"""P01.01: Syntax, strings, slicing, loops and comprehensions

Difficulty: Beginner   Estimated time: 15 minutes
Concepts: variables, f-strings, indexing, slicing, conditions, loops, list comprehensions

Implement five small functions. Signatures and docstrings are the contract.

Level 1 (syntax):   describe_number, mask_account
Level 2 (concept):  initials, squares_of_evens
Level 3 (backend):  summarize_log_lines

Edge cases to consider: zero and negative numbers, `visible=0` (note that `text[-0:]` is the
whole string), repeated whitespace, blank and malformed log lines.

Run the tests:
    uv run pytest tests/labs/p01/test_p01_01_syntax_basics.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p01_python_fundamentals.p01_01_syntax_basics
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
    # TODO: use if / elif / else
    raise NotImplementedError("P01.01 describe_number: not implemented yet")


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
    # TODO: validate the argument, then combine repetition and slicing
    raise NotImplementedError("P01.01 mask_account: not implemented yet")


def initials(full_name: str) -> str:
    """Return the upper-cased first letter of every word.

    Args:
        full_name: words separated by any amount of whitespace.

    Examples:
        initials("ada  lovelace") -> "AL"
        initials("   ")           -> ""
    """
    # TODO: split into words, take index 0 of each, join
    raise NotImplementedError("P01.01 initials: not implemented yet")


def squares_of_evens(numbers: list[int]) -> list[int]:
    """Return the squares of the even numbers, preserving order.

    The input list must not be modified.

    Examples:
        squares_of_evens([1, 2, 3, 4]) -> [4, 16]
        squares_of_evens([])           -> []
    """
    # TODO: write it as one list comprehension
    raise NotImplementedError("P01.01 squares_of_evens: not implemented yet")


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
    # TODO: loop over lines, split each once, accumulate in a dict
    raise NotImplementedError("P01.01 summarize_log_lines: not implemented yet")


if __name__ == "__main__":
    print(mask_account("4111111111111111"))
    print(summarize_log_lines(["info: started", "error: timeout"]))
