"""D04.Q03: Sum of a linked list (reference solution)

Idea: one reference walks the list and a running total grows.
A recursive version is shorter but uses O(n) stack and fails for long lists, because CPython
limits recursion depth (about 1000 frames by default).

Complexity: O(n) time, O(1) space. Java comparison: identical, except that Python ints do not
overflow.

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_q03_sum_list.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d04_linked_lists.d04_q03_sum_list
"""

from dsa.shared import ListNode


def sum_list(head: ListNode | None) -> int:
    """Return the sum of all node values."""
    total, node = 0, head
    while node is not None:
        total, node = total + node.value, node.next
    return total


if __name__ == "__main__":
    print(sum_list(ListNode(1, ListNode(2))))
