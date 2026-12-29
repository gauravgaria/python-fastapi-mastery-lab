"""D11.Q07: Find the node where a cycle begins (reference solution)

Why it works: let a be the distance from head to the entry and b the distance from the entry
to the meeting point. Slow walked a + b, fast twice that, and the difference is a whole number
of cycle lengths. So a is congruent to -b: walking a steps from the meeting point reaches the
entry, exactly when a walker from head does.

Brute force: the first node found twice in a visited set, O(n) space.
Complexity: O(n) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q07_cycle_entry.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q07_cycle_entry
"""

from dsa.shared import ListNode


def cycle_entry(head: ListNode | None) -> ListNode | None:
    """Return the node at which the cycle starts, or None."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            walker = head
            while walker is not slow:
                walker, slow = walker.next, slow.next
            return walker
    return None


def _brute_force(head: ListNode | None) -> ListNode | None:
    seen = set()
    while head is not None and head not in seen:
        seen.add(head)
        head = head.next
    return head


if __name__ == "__main__":
    tail = ListNode(3)
    second = ListNode(2, tail)
    tail.next = second
    print(cycle_entry(ListNode(1, second)).value)
