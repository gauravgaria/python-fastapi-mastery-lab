"""D04.L01: Singly linked list

Level: Beginner   Estimated time: 45 minutes   Priority: A
Prerequisites: D02.L01
Concept note: dsa/concepts/d04_linked_lists.md

Objective: build a linked list with head, tail and size, and keep all three correct after every
operation. Compare the costs with a Python list.

Contract (`self.head`, `self.tail` and `self.size` are already set up):
- iteration yields the values from head to tail
- prepend and append add at the start and end
- insert(index, value): valid indexes are 0..size, otherwise IndexError
- find(value): index of the first match, or -1
- remove_value(value): remove the first match and return True, or False when absent
- pop_at(index): remove and return the value; valid indexes are 0..size-1, otherwise IndexError
Negative indexes are invalid. A failed operation changes nothing.

Examples: append 1, append 2, prepend 0 gives 0 -> 1 -> 2; pop_at(1) returns 1
Edge cases: empty list (head and tail are None), one node, removing the tail, duplicates.
Complexity target: prepend and append O(1); search, insert and delete O(n).

Run the tests:
    uv run pytest tests/dsa/d04/test_d04_l01_singly_linked_list.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d04_linked_lists.d04_l01_singly_linked_list
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D04.L01 1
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
        # TODO: follow next until None
        raise NotImplementedError("D04.L01 SinglyLinkedList.__iter__: not implemented yet")

    def prepend(self, value: int) -> None:
        """Add a value at the start."""
        # TODO: what changes when the list was empty?
        raise NotImplementedError("D04.L01 SinglyLinkedList.prepend: not implemented yet")

    def append(self, value: int) -> None:
        """Add a value at the end in O(1)."""
        # TODO: use the tail; handle the empty list
        raise NotImplementedError("D04.L01 SinglyLinkedList.append: not implemented yet")

    def insert(self, index: int, value: int) -> None:
        """Insert a value so that it ends up at `index`."""
        # TODO: reuse prepend and append for the two ends
        raise NotImplementedError("D04.L01 SinglyLinkedList.insert: not implemented yet")

    def find(self, value: int) -> int:
        """Return the index of the first match, or -1."""
        # TODO: count while traversing
        raise NotImplementedError("D04.L01 SinglyLinkedList.find: not implemented yet")

    def remove_value(self, value: int) -> bool:
        """Remove the first match and report whether one existed."""
        # TODO: find, then delete by position
        raise NotImplementedError("D04.L01 SinglyLinkedList.remove_value: not implemented yet")

    def pop_at(self, index: int) -> int:
        """Remove the node at `index` and return its value."""
        # TODO: stop at the predecessor; remember to move the tail when needed
        raise NotImplementedError("D04.L01 SinglyLinkedList.pop_at: not implemented yet")


if __name__ == "__main__":
    items = SinglyLinkedList()
    for number in (1, 2, 3):
        items.append(number)
    print(list(items))
