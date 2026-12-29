"""D04.L03: Doubly linked list

Level: Intermediate   Estimated time: 35 minutes   Priority: B
Prerequisites: D04.L01
Concept note: dsa/concepts/d04_linked_lists.md

Objective: maintain both `prev` and `next`, so the list can be walked in both directions and a
known node can be removed without searching for its predecessor.

Contract: as D04.L01, plus `backward()` yielding the values from tail to head.
head.prev and tail.next are None.

Examples: after appending 1, 2, 3, backward() yields 3, 2, 1
Edge cases: empty list, one node, removing head or tail.
Complexity target: operations at either end O(1); by position O(n).

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_l03_doubly_linked_list.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d04_linked_lists.d04_l03_doubly_linked_list
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D04.L03 1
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
        # TODO: follow next
        raise NotImplementedError("D04.L03 DoublyLinkedList.__iter__: not implemented yet")

    def backward(self) -> Iterator[int]:
        """Yield the values from tail to head."""
        # TODO: follow prev
        raise NotImplementedError("D04.L03 DoublyLinkedList.backward: not implemented yet")

    def prepend(self, value: int) -> None:
        """Add a value at the start."""
        # TODO: link between None and the current head
        raise NotImplementedError("D04.L03 DoublyLinkedList.prepend: not implemented yet")

    def append(self, value: int) -> None:
        """Add a value at the end."""
        # TODO: link between the current tail and None
        raise NotImplementedError("D04.L03 DoublyLinkedList.append: not implemented yet")

    def insert(self, index: int, value: int) -> None:
        """Insert a value so that it ends up at `index`."""
        # TODO: find the node that will follow the new one
        raise NotImplementedError("D04.L03 DoublyLinkedList.insert: not implemented yet")

    def find(self, value: int) -> int:
        """Return the index of the first match, or -1."""
        # TODO: count while traversing
        raise NotImplementedError("D04.L03 DoublyLinkedList.find: not implemented yet")

    def remove_value(self, value: int) -> bool:
        """Remove the first match and report whether one existed."""
        # TODO: find, then delete by position
        raise NotImplementedError("D04.L03 DoublyLinkedList.remove_value: not implemented yet")

    def pop_at(self, index: int) -> int:
        """Remove the node at `index` and return its value."""
        # TODO: join the two neighbours; either one may be missing
        raise NotImplementedError("D04.L03 DoublyLinkedList.pop_at: not implemented yet")


if __name__ == "__main__":
    items = DoublyLinkedList()
    for number in (1, 2, 3):
        items.append(number)
    print(list(items), list(items.backward()))
