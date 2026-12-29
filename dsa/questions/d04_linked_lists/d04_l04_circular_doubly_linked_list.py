"""D04.L04: Circular doubly linked list

Level: Advanced   Estimated time: 30 minutes   Priority: C
Prerequisites: D04.L02, D04.L03
Concept note: dsa/concepts/d04_linked_lists.md

Objective: combine both invariants: every node has a previous and a next, and the ends meet.

Contract: as D04.L03, with head.prev being tail and tail.next being head. Forward and backward
traversal each visit every node exactly once.

Examples: after appending 1, 2, 3: head.prev.value == 3 and backward() yields 3, 2, 1
Edge cases: empty list, one node (it is its own prev and next), removing head or tail.
Complexity target: operations at either end O(1); by position O(n).

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_l04_circular_doubly_linked_list.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d04_linked_lists.d04_l04_circular_doubly_linked_list
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D04.L04 1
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
        # TODO: bound the walk by the size
        raise NotImplementedError("D04.L04 CircularDoublyLinkedList.__iter__: not implemented yet")

    def backward(self) -> Iterator[int]:
        """Yield one full round following prev, starting at tail."""
        # TODO: bound the walk by the size
        raise NotImplementedError("D04.L04 CircularDoublyLinkedList.backward: not implemented yet")

    def prepend(self, value: int) -> None:
        """Add a value at the start."""
        # TODO: link before head, then move head
        raise NotImplementedError("D04.L04 CircularDoublyLinkedList.prepend: not implemented yet")

    def append(self, value: int) -> None:
        """Add a value at the end."""
        # TODO: link before head, then move tail
        raise NotImplementedError("D04.L04 CircularDoublyLinkedList.append: not implemented yet")

    def insert(self, index: int, value: int) -> None:
        """Insert a value so that it ends up at `index`."""
        # TODO: the two ends are special cases
        raise NotImplementedError("D04.L04 CircularDoublyLinkedList.insert: not implemented yet")

    def find(self, value: int) -> int:
        """Return the index of the first match, or -1."""
        # TODO: iteration is already bounded
        raise NotImplementedError("D04.L04 CircularDoublyLinkedList.find: not implemented yet")

    def remove_value(self, value: int) -> bool:
        """Remove the first match and report whether one existed."""
        # TODO: find, then delete by position
        raise NotImplementedError(
            "D04.L04 CircularDoublyLinkedList.remove_value: not implemented yet"
        )

    def pop_at(self, index: int) -> int:
        """Remove the node at `index` and return its value."""
        # TODO: join the neighbours, then fix head and tail
        raise NotImplementedError("D04.L04 CircularDoublyLinkedList.pop_at: not implemented yet")


if __name__ == "__main__":
    ring = CircularDoublyLinkedList()
    for number in (1, 2, 3):
        ring.append(number)
    print(list(ring), list(ring.backward()), ring.head.prev.value)
