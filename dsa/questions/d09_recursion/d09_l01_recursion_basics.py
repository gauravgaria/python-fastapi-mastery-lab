"""D09.L01: Base case, recursive case and the call stack

Level: Beginner   Estimated time: 30 minutes   Priority: A
Prerequisites: D01.L01
Concept note: dsa/concepts/d09_recursion.md

Objective: see the call stack, make progress towards a base case and compare with iteration.

Contract:
- recursive_sum and iterative_sum: the sum of the values; recursive_sum must call itself
- call_trace(n): the messages of a recursion from n down to 0: "enter k" on the way down,
  "base 0" once, then "exit k" on the way up; ValueError if n < 0
- nesting_depth(value): 0 for an integer, otherwise 1 + the deepest child (an empty list is 1)
- flatten(nested): all integers from left to right, recursively
- flatten_iterative(nested): the same with your own stack, so that 10,000 levels of nesting
  work although they exceed Python's recursion limit

Examples: call_trace(1) -> ["enter 1", "base 0", "exit 1"]; flatten([1, [2, [3]]]) -> [1, 2, 3]
Edge cases: empty input, empty sublists, very deep nesting.

Run the tests:
    uv run pytest tests/dsa/d09/test_d09_l01_recursion_basics.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d09_recursion.d09_l01_recursion_basics
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D09.L01 1
"""

from collections.abc import Sequence

type Nested = int | list["Nested"]


def recursive_sum(values: Sequence[int]) -> int:
    """Return the sum of `values` using recursion."""
    # TODO: sum from an index, so that nothing is copied
    raise NotImplementedError("D09.L01 recursive_sum: not implemented yet")


def iterative_sum(values: Sequence[int]) -> int:
    """Return the sum of `values` using a loop."""
    # TODO: a running total
    raise NotImplementedError("D09.L01 iterative_sum: not implemented yet")


def call_trace(n: int) -> list[str]:
    """Return the enter, base and exit messages of a countdown recursion."""
    # TODO: append before and after the recursive call
    raise NotImplementedError("D09.L01 call_trace: not implemented yet")


def nesting_depth(value: Nested) -> int:
    """Return how deeply lists are nested."""
    # TODO: an int is the base case
    raise NotImplementedError("D09.L01 nesting_depth: not implemented yet")


def flatten(nested: list[Nested]) -> list[int]:
    """Return every integer, left to right, using recursion."""
    # TODO: extend with the flattened child
    raise NotImplementedError("D09.L01 flatten: not implemented yet")


def flatten_iterative(nested: list[Nested]) -> list[int]:
    """Return every integer, left to right, using an explicit stack."""
    # TODO: a stack of iterators keeps the order without recursion
    raise NotImplementedError("D09.L01 flatten_iterative: not implemented yet")


if __name__ == "__main__":
    print(call_trace(2), flatten([1, [2, [3]]]))
