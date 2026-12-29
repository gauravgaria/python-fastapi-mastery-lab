"""D02.L01: Python list versus typed array (reference solution)

Idea: a list is a dynamic array of references to objects; array.array stores the raw numbers
themselves, so it is compact and type restricted. Both are contiguous:

    operation          list / array
    read by index      O(1)
    append             amortized O(1)
    insert/delete at i O(n - i) (everything after i moves)
    search by value    O(n)

A list slice copies the selected references: O(k) time and space.

NumPy goes further than array.array with vectorised arithmetic over typed buffers, which is why
feature matrices and embeddings are NumPy arrays or tensors. It is not needed for these
exercises and is not a dependency here.

Java comparison: list is like ArrayList<Object>; array("q") is like long[].

Run the tests:
    uv run pytest tests/dsa/d02/test_d02_l01_lists_and_arrays.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d02_arrays_lists.d02_l01_lists_and_arrays
"""

from array import array
from collections.abc import Iterable


def make_int_array(values: Iterable[int]) -> array:
    """Return a signed 64-bit array of the values."""
    return array("q", values)


def payload_bytes(count: int) -> int:
    """Return the bytes occupied by `count` values of a "q" array."""
    return count * array("q").itemsize


def array_accepts(value: object) -> bool:
    """Return True if a "q" array can store `value`."""
    try:
        array("q").append(value)
    except (TypeError, OverflowError):
        return False
    return True


def insert_at(values: list[int], index: int, value: int) -> int:
    """Insert in place and return the number of shifted elements."""
    if not 0 <= index <= len(values):
        raise IndexError(f"insert index {index} out of range")
    shifted = len(values) - index
    values.insert(index, value)
    return shifted


def delete_at(values: list[int], index: int) -> tuple[int, int]:
    """Delete in place and return the removed value and the shift count."""
    if not 0 <= index < len(values):
        raise IndexError(f"delete index {index} out of range")
    shifted = len(values) - index - 1
    return values.pop(index), shifted


def every_second_reversed(values: list[int]) -> list[int]:
    """Return every second item starting from the end."""
    return values[::-2]


if __name__ == "__main__":
    numbers = [1, 2, 3]
    print(insert_at(numbers, 0, 9), numbers, make_int_array(numbers))
