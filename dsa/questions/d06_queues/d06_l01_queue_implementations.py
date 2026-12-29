"""D06.L01: FIFO queues and a ring buffer

Level: Intermediate   Estimated time: 50 minutes   Priority: A
Prerequisites: D04.L01, D05.L01
Concept note: dsa/concepts/d06_queues.md

Objective: implement first-in-first-out behaviour four ways and see why list.pop(0) is costly.

Contract:
- ListQueue (baseline), LinkedQueue, DequeQueue: enqueue(value), dequeue(), peek(),
  len(queue), is_empty(). dequeue and peek on empty raise IndexError
- RingQueue(capacity): the same operations plus is_full(), in a fixed buffer. capacity < 1
  raises ValueError (already written); enqueue on a full queue raises OverflowError and changes
  nothing
- front_removal_shifts(n): total elements moved when a list of n items is drained with pop(0);
  ValueError if n < 0

Examples: enqueue 1, 2: dequeue() -> 1; front_removal_shifts(4) -> 6
Edge cases: underflow, overflow, wrap-around in the ring, reuse after emptying.
Complexity target: O(1) per operation except the list baseline's dequeue.

Run the tests:
    uv run pytest tests/dsa/d06/test_d06_l01_queue_implementations.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d06_queues.d06_l01_queue_implementations
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D06.L01 1
"""

from collections import deque

from dsa.shared import ListNode


class ListQueue:
    """Queue on a list: the baseline with a slow dequeue."""

    def __init__(self) -> None:
        """Create an empty queue."""
        self._items: list[int] = []

    def enqueue(self, value: int) -> None:
        """Add at the back."""
        # TODO: add at the end of the list
        raise NotImplementedError("D06.L01 ListQueue.enqueue: not implemented yet")

    def dequeue(self) -> int:
        """Remove and return the oldest value."""
        # TODO: remove from the front
        raise NotImplementedError("D06.L01 ListQueue.dequeue: not implemented yet")

    def peek(self) -> int:
        """Return the oldest value."""
        # TODO: the front item
        raise NotImplementedError("D06.L01 ListQueue.peek: not implemented yet")

    def __len__(self) -> int:
        """Return the number of values."""
        # TODO: delegate
        raise NotImplementedError("D06.L01 ListQueue.__len__: not implemented yet")

    def is_empty(self) -> bool:
        """Return True when nothing is waiting."""
        # TODO: delegate
        raise NotImplementedError("D06.L01 ListQueue.is_empty: not implemented yet")


class LinkedQueue:
    """Queue on linked nodes with head and tail."""

    def __init__(self) -> None:
        """Create an empty queue."""
        self._head: ListNode | None = None
        self._tail: ListNode | None = None
        self._size = 0

    def enqueue(self, value: int) -> None:
        """Add at the back."""
        # TODO: the empty queue sets both ends
        raise NotImplementedError("D06.L01 LinkedQueue.enqueue: not implemented yet")

    def dequeue(self) -> int:
        """Remove and return the oldest value."""
        # TODO: clear the tail when the queue becomes empty
        raise NotImplementedError("D06.L01 LinkedQueue.dequeue: not implemented yet")

    def peek(self) -> int:
        """Return the oldest value."""
        # TODO: raise IndexError when empty
        raise NotImplementedError("D06.L01 LinkedQueue.peek: not implemented yet")

    def __len__(self) -> int:
        """Return the number of values."""
        # TODO: a maintained counter
        raise NotImplementedError("D06.L01 LinkedQueue.__len__: not implemented yet")

    def is_empty(self) -> bool:
        """Return True when nothing is waiting."""
        # TODO: look at the head
        raise NotImplementedError("D06.L01 LinkedQueue.is_empty: not implemented yet")


class DequeQueue:
    """Queue on collections.deque."""

    def __init__(self) -> None:
        """Create an empty queue."""
        self._items: deque[int] = deque()

    def enqueue(self, value: int) -> None:
        """Add at the back."""
        # TODO: add on one side
        raise NotImplementedError("D06.L01 DequeQueue.enqueue: not implemented yet")

    def dequeue(self) -> int:
        """Remove and return the oldest value."""
        # TODO: remove from the other side
        raise NotImplementedError("D06.L01 DequeQueue.dequeue: not implemented yet")

    def peek(self) -> int:
        """Return the oldest value."""
        # TODO: the leftmost item
        raise NotImplementedError("D06.L01 DequeQueue.peek: not implemented yet")

    def __len__(self) -> int:
        """Return the number of values."""
        # TODO: delegate
        raise NotImplementedError("D06.L01 DequeQueue.__len__: not implemented yet")

    def is_empty(self) -> bool:
        """Return True when nothing is waiting."""
        # TODO: delegate
        raise NotImplementedError("D06.L01 DequeQueue.is_empty: not implemented yet")


class RingQueue:
    """Bounded queue in a fixed-size circular buffer."""

    def __init__(self, capacity: int) -> None:
        """Allocate the buffer.

        Raises:
            ValueError: if `capacity` is less than 1.
        """
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._slots: list[int | None] = [None] * capacity
        self._head = 0
        self._size = 0

    def enqueue(self, value: int) -> None:
        """Add at the back; OverflowError when full."""
        # TODO: compute the free slot with the modulo operator
        raise NotImplementedError("D06.L01 RingQueue.enqueue: not implemented yet")

    def dequeue(self) -> int:
        """Remove and return the oldest value."""
        # TODO: advance the head index, wrapping around
        raise NotImplementedError("D06.L01 RingQueue.dequeue: not implemented yet")

    def peek(self) -> int:
        """Return the oldest value."""
        # TODO: raise IndexError when empty
        raise NotImplementedError("D06.L01 RingQueue.peek: not implemented yet")

    def __len__(self) -> int:
        """Return the number of values."""
        # TODO: a maintained counter
        raise NotImplementedError("D06.L01 RingQueue.__len__: not implemented yet")

    def is_empty(self) -> bool:
        """Return True when nothing is waiting."""
        # TODO: compare the size
        raise NotImplementedError("D06.L01 RingQueue.is_empty: not implemented yet")

    def is_full(self) -> bool:
        """Return True when no slot is free."""
        # TODO: compare with the buffer length
        raise NotImplementedError("D06.L01 RingQueue.is_full: not implemented yet")


def front_removal_shifts(n: int) -> int:
    """Return the element moves needed to drain an n-item list with pop(0)."""
    # TODO: each pop(0) moves every item that remains
    raise NotImplementedError("D06.L01 front_removal_shifts: not implemented yet")


if __name__ == "__main__":
    ring = RingQueue(2)
    ring.enqueue(1)
    ring.enqueue(2)
    print(ring.dequeue(), ring.is_full(), front_removal_shifts(4))
