"""D04.Q04: Minimum and maximum of a linked list (reference solution)

Idea: start both results at the head value, then update each while walking.
Starting at 0 would be wrong for all-positive (minimum) or all-negative (maximum) input.

Complexity: O(n) time, O(1) space. Java comparison: IntSummaryStatistics does the same.

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_q04_min_and_max.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d04_linked_lists.d04_q04_min_and_max
"""

from dsa.shared import ListNode


def min_max(head: ListNode | None) -> tuple[int, int]:
    """Return the smallest and largest node values."""
    if head is None:
        raise ValueError("min_max of an empty list")
    lowest = highest = head.value
    node = head.next
    while node is not None:
        lowest = min(lowest, node.value)
        highest = max(highest, node.value)
        node = node.next
    return lowest, highest


if __name__ == "__main__":
    print(min_max(ListNode(3, ListNode(1, ListNode(4)))))
