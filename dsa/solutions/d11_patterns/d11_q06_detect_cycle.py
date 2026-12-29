"""D11.Q06: Detect a cycle in a linked list (reference solution)

Idea: slow moves one step, fast moves two. Without a cycle fast reaches None. With a cycle
both end up inside it, where the gap shrinks by one each round, so they must meet.

Brute force: remember visited nodes in a set, O(n) space.
Complexity: O(n) time, O(1) space.
Java comparison: identical; compare references with ==, in Python with `is`.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q06_detect_cycle.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q06_detect_cycle
"""

from dsa.shared import ListNode


def has_cycle(head: ListNode | None) -> bool:
    """Return True if the list loops back on itself."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def _brute_force(head: ListNode | None) -> bool:
    seen = set()
    while head is not None:
        if head in seen:
            return True
        seen.add(head)
        head = head.next
    return False


if __name__ == "__main__":
    print(has_cycle(ListNode(1, ListNode(2))))
