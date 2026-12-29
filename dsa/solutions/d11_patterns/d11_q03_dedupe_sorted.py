"""D11.Q03: Remove duplicates from sorted data in place (reference solution)

Invariant: values[:write] are the distinct values seen so far, in order. Because the data is
sorted, a value is new exactly when it differs from values[write - 1].

Dry run [1,1,2,3,3]: write=1; 1 is a repeat; write 2 at index 1; write 3 at index 2; k=3.
Brute force: build a set and sort it, which needs O(n) extra space.

Complexity: O(n) time, O(1) space.
Java comparison: identical, returning the logical length of the array.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q03_dedupe_sorted.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q03_dedupe_sorted
"""


def dedupe_sorted(values: list[int]) -> int:
    """Move the distinct values to the front and return how many there are."""
    write = 0
    for value in values:
        if write == 0 or value != values[write - 1]:
            values[write] = value
            write += 1
    return write


def _brute_force(values: list[int]) -> int:
    return len(set(values))


if __name__ == "__main__":
    numbers = [1, 1, 2, 3, 3]
    length = dedupe_sorted(numbers)
    print(length, numbers[:length])
