"""D04.L01: Singly linked list (reference solution)

Invariants: head is None exactly when size is 0; tail is the last node and tail.next is None;
following `next` from head visits exactly `size` nodes.

Deleting needs the node **before** the target, because a singly linked node cannot look back.
Whenever the removed node was the tail, the predecessor becomes the tail.

Complexity: prepend/append/pop-front O(1); find/insert/pop_at O(n); O(1) extra space per call.

Python holds object references, not raw addresses: a node stays alive while something refers
to it, so unlinking is enough and there is nothing to free.
Java comparison: java.util.LinkedList is doubly linked; this is the structure underneath the
interview questions. In practice a list or deque is almost always faster in Python.

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_l01_singly_linked_list.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d04_linked_lists.d04_l01_singly_linked_list
"""

from collections.abc import Iterator

from dsa.shared import ListNode


class SinglyLinkedList:
    """A singly linked list of integers."""

    def __init__(self) -> None:
        """Create an empty list."""
        self.head: ListNode | None = None
        self.tail: ListNode | None = None
        self.size = 0

    def __len__(self) -> int:
        """Return the number of nodes."""
        return self.size

    def __iter__(self) -> Iterator[int]:
        """Yield the values from head to tail."""
        node = self.head
        while node is not None:
            yield node.value
            node = node.next

    def prepend(self, value: int) -> None:
        """Add a value at the start."""
        self.head = ListNode(value, self.head)
        if self.tail is None:
            self.tail = self.head
        self.size += 1

    def append(self, value: int) -> None:
        """Add a value at the end in O(1)."""
        node = ListNode(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def insert(self, index: int, value: int) -> None:
        """Insert a value so that it ends up at `index`."""
        if not 0 <= index <= self.size:
            raise IndexError(f"insert index {index} out of range")
        if index == 0:
            self.prepend(value)
        elif index == self.size:
            self.append(value)
        else:
            previous = self._node_at(index - 1)
            previous.next = ListNode(value, previous.next)
            self.size += 1

    def find(self, value: int) -> int:
        """Return the index of the first match, or -1."""
        for index, current in enumerate(self):
            if current == value:
                return index
        return -1

    def remove_value(self, value: int) -> bool:
        """Remove the first match and report whether one existed."""
        index = self.find(value)
        if index < 0:
            return False
        self.pop_at(index)
        return True

    def pop_at(self, index: int) -> int:
        """Remove the node at `index` and return its value."""
        if not 0 <= index < self.size:
            raise IndexError(f"pop index {index} out of range")
        previous = None
        if index == 0:
            node = self.head
            self.head = node.next
        else:
            previous = self._node_at(index - 1)
            node = previous.next
            previous.next = node.next
        if node is self.tail:
            self.tail = previous
        self.size -= 1
        return node.value

    def _node_at(self, index: int) -> ListNode:
        node = self.head
        for _ in range(index):
            node = node.next
        return node


if __name__ == "__main__":
    items = SinglyLinkedList()
    for number in (1, 2, 3):
        items.append(number)
    print(list(items))
