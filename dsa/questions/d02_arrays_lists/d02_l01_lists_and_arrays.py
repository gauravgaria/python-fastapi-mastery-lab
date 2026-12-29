"""D02.L01: Python list versus typed array

Level: Beginner   Estimated time: 45 minutes   Priority: A
Prerequisites: D01.L01
Concept note: dsa/concepts/d02_arrays_lists.md

Objective: use list and array.array, see what insert and delete cost, and know when a typed
array is the better container.

Contract:
- make_int_array: a signed 64-bit array.array (type code "q") holding the values
- payload_bytes: bytes used by the raw values of an array with `count` such items
- array_accepts: True if the value can be appended to a "q" array, else False
- insert_at: insert into the list in place and return how many elements had to shift right.
  Valid indexes are 0..len; anything else (including negatives) raises IndexError
- delete_at: remove in place and return (removed value, elements shifted left). Valid indexes
  are 0..len-1, else IndexError
- every_second_reversed: a new list with the last item, the third from last, and so on

Examples: insert_at([1, 2, 3], 0, 9) -> 3; delete_at([1, 2, 3], 2) -> (3, 0);
every_second_reversed([1, 2, 3, 4, 5]) -> [5, 3, 1]
Edge cases: empty list, insert at the end (no shift), value too large for 64 bits.

Run the tests:
    uv run pytest tests/dsa/d02/test_d02_l01_lists_and_arrays.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d02_arrays_lists.d02_l01_lists_and_arrays
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D02.L01 1
"""

from array import array
from collections.abc import Iterable


def make_int_array(values: Iterable[int]) -> array:
    """Return a signed 64-bit array of the values."""
    # TODO: the first argument of array is a type code
    raise NotImplementedError("D02.L01 make_int_array: not implemented yet")


def payload_bytes(count: int) -> int:
    """Return the bytes occupied by `count` values of a "q" array."""
    # TODO: every array knows the size of one item
    raise NotImplementedError("D02.L01 payload_bytes: not implemented yet")


def array_accepts(value: object) -> bool:
    """Return True if a "q" array can store `value`."""
    # TODO: try it and catch the two ways it can fail
    raise NotImplementedError("D02.L01 array_accepts: not implemented yet")


def insert_at(values: list[int], index: int, value: int) -> int:
    """Insert in place and return the number of shifted elements."""
    # TODO: list.insert accepts out-of-range indexes silently, so check first
    raise NotImplementedError("D02.L01 insert_at: not implemented yet")


def delete_at(values: list[int], index: int) -> tuple[int, int]:
    """Delete in place and return the removed value and the shift count."""
    # TODO: negative indexes are not allowed by this contract
    raise NotImplementedError("D02.L01 delete_at: not implemented yet")


def every_second_reversed(values: list[int]) -> list[int]:
    """Return every second item starting from the end."""
    # TODO: a slice step can be negative
    raise NotImplementedError("D02.L01 every_second_reversed: not implemented yet")


if __name__ == "__main__":
    numbers = [1, 2, 3]
    print(insert_at(numbers, 0, 9), numbers, make_int_array(numbers))
