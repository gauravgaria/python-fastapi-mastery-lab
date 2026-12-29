"""D04.L04: Circular doubly linked list (reference solution)

Invariants: node.next.prev is node for every node; the tail is head.prev; `size` steps in either
direction return to the start.

Because there are no missing neighbours, linking and unlinking have no None branches. The only
special cases are the empty list and moving `head` or `tail`.

Complexity: as D04.L03. Java comparison: java.util.LinkedList is not circular; many C
implementations use a circular list with a sentinel node to remove the special cases.

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_l04_circular_doubly_linked_list.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d04_linked_lists.d04_l04_circular_doubly_linked_list
"""

from collections.abc import Iterator

from dsa.shared import DListNode


class CircularDoublyLinkedList:
    """A circular doubly linked list of integers."""

    def __init__(self) -> None:
        """Create an empty list."""
        self.head: DListNode | None = None
        self.tail: DListNode | None = None
        self.size = 0

    def __len__(self) -> int:
        """Return the number of nodes."""
        return self.size

    def __iter__(self) -> Iterator[int]:
        """Yield one full round following next."""
        node = self.head
        for _ in range(self.size):
            yield node.value
            node = node.next

    def backward(self) -> Iterator[int]:
        """Yield one full round following prev, starting at tail."""
        node = self.tail
        for _ in range(self.size):
            yield node.value
            node = node.prev

    def prepend(self, value: int) -> None:
        """Add a value at the start."""
        self.head = self._link_before(self.head, value)

    def append(self, value: int) -> None:
        """Add a value at the end."""
        self.tail = self._link_before(self.head, value)

    def insert(self, index: int, value: int) -> None:
        """Insert a value so that it ends up at `index`."""
        if not 0 <= index <= self.size:
            raise IndexError(f"insert index {index} out of range")
        if index == 0:
            self.prepend(value)
        elif index == self.size:
            self.append(value)
        else:
            self._link_before(self._node_at(index), value)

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
        node = self._node_at(index)
        if self.size == 1:
            self.head = self.tail = None
        else:
            node.prev.next = node.next
            node.next.prev = node.prev
            if node is self.head:
                self.head = node.next
            if node is self.tail:
                self.tail = node.prev
        self.size -= 1
        return node.value

    def _link_before(self, following: DListNode | None, value: int) -> DListNode:
        node = DListNode(value)
        if following is None:
            node.prev = node.next = node
            self.head = self.tail = node
        else:
            node.prev, node.next = following.prev, following
            following.prev.next = node
            following.prev = node
        self.size += 1
        return node

    def _node_at(self, index: int) -> DListNode:
        node = self.head
        for _ in range(index):
            node = node.next
        return node


if __name__ == "__main__":
    ring = CircularDoublyLinkedList()
    for number in (1, 2, 3):
        ring.append(number)
    print(list(ring), list(ring.backward()), ring.head.prev.value)
