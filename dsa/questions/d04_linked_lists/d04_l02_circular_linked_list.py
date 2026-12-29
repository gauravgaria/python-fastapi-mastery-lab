"""D04.L02: Circular singly linked list

Level: Intermediate   Estimated time: 30 minutes   Priority: C
Prerequisites: D04.L01
Concept note: dsa/concepts/d04_linked_lists.md

Objective: keep the circular invariant while supporting the same operations as D04.L01.

Contract: identical to D04.L01, with one change of shape: tail.next is head (a single node
points to itself), and iteration stops after one full round.

Examples: after appending 1, 2, 3 iteration yields 1, 2, 3 and tail.next.value == 1
Edge cases: empty list, one node, removing the head (the tail must be re-pointed), removing
the tail.
Complexity target: prepend and append O(1); search, insert and delete O(n).

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_l02_circular_linked_list.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d04_linked_lists.d04_l02_circular_linked_list
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D04.L02 1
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
        # TODO: there is no None to stop at
        raise NotImplementedError("D04.L02 CircularSinglyLinkedList.__iter__: not implemented yet")

    def prepend(self, value: int) -> None:
        """Add a value at the start."""
        # TODO: link between tail and head, then move head
        raise NotImplementedError("D04.L02 CircularSinglyLinkedList.prepend: not implemented yet")

    def append(self, value: int) -> None:
        """Add a value at the end in O(1)."""
        # TODO: link between tail and head, then move tail
        raise NotImplementedError("D04.L02 CircularSinglyLinkedList.append: not implemented yet")

    def insert(self, index: int, value: int) -> None:
        """Insert a value so that it ends up at `index`."""
        # TODO: the two ends are special cases
        raise NotImplementedError("D04.L02 CircularSinglyLinkedList.insert: not implemented yet")

    def find(self, value: int) -> int:
        """Return the index of the first match, or -1."""
        # TODO: iteration is already bounded
        raise NotImplementedError("D04.L02 CircularSinglyLinkedList.find: not implemented yet")

    def remove_value(self, value: int) -> bool:
        """Remove the first match and report whether one existed."""
        # TODO: find, then delete by position
        raise NotImplementedError(
            "D04.L02 CircularSinglyLinkedList.remove_value: not implemented yet"
        )

    def pop_at(self, index: int) -> int:
        """Remove the node at `index` and return its value."""
        # TODO: the predecessor of the head is the tail
        raise NotImplementedError("D04.L02 CircularSinglyLinkedList.pop_at: not implemented yet")


if __name__ == "__main__":
    ring = CircularSinglyLinkedList()
    for number in (1, 2, 3):
        ring.append(number)
    print(list(ring), ring.tail.next.value)
