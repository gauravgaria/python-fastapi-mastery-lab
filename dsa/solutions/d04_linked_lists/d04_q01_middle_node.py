"""D04.Q01: Middle node of a linked list (reference solution)

Idea: two references; one moves two steps while the other moves one. When the fast one reaches
the end, the slow one is half way.

Dry run 1,2,3,4: start (slow=1, fast=1) -> (2, 3) -> (3, None). Answer 3, the second middle.

Brute force: count the nodes, then walk n // 2 steps (two passes, also O(n) and O(1)).

Complexity: O(n) time, O(1) space. Java comparison: identical.

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_q01_middle_node.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d04_linked_lists.d04_q01_middle_node
"""

from dsa.shared import ListNode


def find_midpoint(head: ListNode | None) -> ListNode | None:
    """Return the middle node (the second one for even lengths)."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


def _brute_force(head: ListNode | None) -> ListNode | None:
    length, node = 0, head
    while node is not None:
        length, node = length + 1, node.next
    node = head
    for _ in range(length // 2):
        node = node.next
    return node


if __name__ == "__main__":
    from_list = ListNode(1, ListNode(2, ListNode(3)))
    print(find_midpoint(from_list))
