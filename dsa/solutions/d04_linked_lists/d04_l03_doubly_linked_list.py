"""D04.L03: Doubly linked list (reference solution)

Invariants: for every adjacent pair, first.next is second and second.prev is first; head.prev
and tail.next are None.

Unlinking one node is symmetric: connect its two neighbours, using head or tail when a
neighbour is missing. Writing that once keeps every delete path correct. Walking from the nearer
end halves the average traversal, without changing O(n).

Java comparison: this is what java.util.LinkedList does.
Use in practice: the ordering half of an LRU cache (collections.OrderedDict has one inside).

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_l03_doubly_linked_list.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d04_linked_lists.d04_l03_doubly_linked_list
"""

from collections.abc import Iterator

from dsa.shared import DListNode


class DoublyLinkedList:
    """A doubly linked list of integers."""

    def __init__(self) -> None:
        """Create an empty list."""
        self.head: DListNode | None = None
        self.tail: DListNode | None = None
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

    def backward(self) -> Iterator[int]:
        """Yield the values from tail to head."""
        node = self.tail
        while node is not None:
            yield node.value
            node = node.prev

    def prepend(self, value: int) -> None:
        """Add a value at the start."""
        self._link(value, None, self.head)

    def append(self, value: int) -> None:
        """Add a value at the end."""
        self._link(value, self.tail, None)

    def insert(self, index: int, value: int) -> None:
        """Insert a value so that it ends up at `index`."""
        if not 0 <= index <= self.size:
            raise IndexError(f"insert index {index} out of range")
        if index == self.size:
            self.append(value)
        else:
            following = self._node_at(index)
            self._link(value, following.prev, following)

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
        if node.prev is None:
            self.head = node.next
        else:
            node.prev.next = node.next
        if node.next is None:
            self.tail = node.prev
        else:
            node.next.prev = node.prev
        self.size -= 1
        return node.value

    def _link(self, value: int, previous: DListNode | None, following: DListNode | None) -> None:
        node = DListNode(value, previous, following)
        if previous is None:
            self.head = node
        else:
            previous.next = node
        if following is None:
            self.tail = node
        else:
            following.prev = node
        self.size += 1

    def _node_at(self, index: int) -> DListNode:
        if index < self.size // 2:
            node = self.head
            for _ in range(index):
                node = node.next
        else:
            node = self.tail
            for _ in range(self.size - 1 - index):
                node = node.prev
        return node


if __name__ == "__main__":
    items = DoublyLinkedList()
    for number in (1, 2, 3):
        items.append(number)
    print(list(items), list(items.backward()))
