"""D04.L02: Circular singly linked list (reference solution)

Invariants: when size > 0, tail.next is head; `size` steps from head return to head. There is no
None inside the ring, so traversal must be bounded by the size or by returning to the head.

prepend and append link the new node in the same place (between tail and head); they differ only
in whether head or tail then moves to it.

Complexity: as D04.L01. Java comparison: there is no circular list in the JDK.
Use in practice: round-robin scheduling over a fixed set of workers.

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_l02_circular_linked_list.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d04_linked_lists.d04_l02_circular_linked_list
"""

from collections.abc import Iterator

from dsa.shared import ListNode


class CircularSinglyLinkedList:
    """A circular singly linked list of integers."""

    def __init__(self) -> None:
        """Create an empty list."""
        self.head: ListNode | None = None
        self.tail: ListNode | None = None
        self.size = 0

    def __len__(self) -> int:
        """Return the number of nodes."""
        return self.size

    def __iter__(self) -> Iterator[int]:
        """Yield the values of one full round, starting at head."""
        node = self.head
        for _ in range(self.size):
            yield node.value
            node = node.next

    def prepend(self, value: int) -> None:
        """Add a value at the start."""
        self.head = self._link_after_tail(value)

    def append(self, value: int) -> None:
        """Add a value at the end in O(1)."""
        self.tail = self._link_after_tail(value)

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
        previous = self.tail if index == 0 else self._node_at(index - 1)
        node = previous.next
        if self.size == 1:
            self.head = self.tail = None
        else:
            previous.next = node.next
            if node is self.head:
                self.head = node.next
            if node is self.tail:
                self.tail = previous
        self.size -= 1
        return node.value

    def _link_after_tail(self, value: int) -> ListNode:
        node = ListNode(value)
        if self.tail is None:
            node.next = node
            self.head = self.tail = node
        else:
            node.next = self.head
            self.tail.next = node
        self.size += 1
        return node

    def _node_at(self, index: int) -> ListNode:
        node = self.head
        for _ in range(index):
            node = node.next
        return node


if __name__ == "__main__":
    ring = CircularSinglyLinkedList()
    for number in (1, 2, 3):
        ring.append(number)
    print(list(ring), ring.tail.next.value)
