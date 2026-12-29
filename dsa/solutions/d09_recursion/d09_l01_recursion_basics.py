"""D09.L01: Base case, recursive case and the call stack (reference solution)

Every recursion needs a base case, and each call must get closer to it. Each pending call keeps
a frame, so auxiliary space is proportional to the depth.

Recursion tree for recursive_sum([1,2,3]): a single chain 3 frames deep; for nested lists the
tree has one child per element.

CPython does not eliminate tail calls and limits depth (sys.getrecursionlimit, about 1000).
Raising the limit only moves the crash; for deep input, keep your own stack.

Complexity: all functions are O(total elements); recursive ones use O(depth) stack space.
recursive_sum here is index based to avoid O(n^2) slicing.
Java comparison: StackOverflowError is Python's RecursionError.

Run the tests:
    uv run pytest tests/dsa/d09/test_d09_l01_recursion_basics.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d09_recursion.d09_l01_recursion_basics
"""

from collections.abc import Sequence

type Nested = int | list["Nested"]


def recursive_sum(values: Sequence[int]) -> int:
    """Return the sum of `values` using recursion."""

    def total(index: int) -> int:
        return 0 if index == len(values) else values[index] + total(index + 1)

    return total(0)


def iterative_sum(values: Sequence[int]) -> int:
    """Return the sum of `values` using a loop."""
    total = 0
    for value in values:
        total += value
    return total


def call_trace(n: int) -> list[str]:
    """Return the enter, base and exit messages of a countdown recursion."""
    if n < 0:
        raise ValueError("n must not be negative")
    if n == 0:
        return ["base 0"]
    return [f"enter {n}", *call_trace(n - 1), f"exit {n}"]


def nesting_depth(value: Nested) -> int:
    """Return how deeply lists are nested."""
    if isinstance(value, int):
        return 0
    return 1 + max((nesting_depth(child) for child in value), default=0)


def flatten(nested: list[Nested]) -> list[int]:
    """Return every integer, left to right, using recursion."""
    result: list[int] = []
    for item in nested:
        result.extend([item] if isinstance(item, int) else flatten(item))
    return result


def flatten_iterative(nested: list[Nested]) -> list[int]:
    """Return every integer, left to right, using an explicit stack."""
    result: list[int] = []
    stack = [iter(nested)]
    while stack:
        for item in stack[-1]:
            if isinstance(item, int):
                result.append(item)
            else:
                stack.append(iter(item))
                break
        else:
            stack.pop()
    return result


if __name__ == "__main__":
    print(call_trace(2), flatten([1, [2, [3]]]))
