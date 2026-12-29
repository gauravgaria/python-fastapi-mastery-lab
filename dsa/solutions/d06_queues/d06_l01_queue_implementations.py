"""D06.L01: FIFO queues and a ring buffer (reference solution)

Idea: a queue adds at one end and removes at the other.
- list.pop(0) shifts every remaining item: O(n) per dequeue, n(n-1)/2 moves to drain.
- deque.popleft() is O(1). It is the idiomatic queue for one thread.
- linked queue: dequeue at head, enqueue at tail.
- ring buffer: a fixed array, the index of the oldest item and the size. The free slot is
  (head + size) % capacity, so indexes wrap around and nothing shifts. Keeping `size`
  distinguishes full from empty without wasting a slot.

Java comparison: ArrayDeque; ArrayBlockingQueue is the bounded, thread-safe ring.
Use in practice: a bounded queue is the simplest form of backpressure in front of a slow model
call. For threads use queue.Queue; for coroutines asyncio.Queue.

Run the tests:
    uv run pytest tests/dsa/d06/test_d06_l01_queue_implementations.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d06_queues.d06_l01_queue_implementations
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
        self._items.append(value)

    def dequeue(self) -> int:
        """Remove and return the oldest value."""
        return self._items.pop(0)

    def peek(self) -> int:
        """Return the oldest value."""
        return self._items[0]

    def __len__(self) -> int:
        """Return the number of values."""
        return len(self._items)

    def is_empty(self) -> bool:
        """Return True when nothing is waiting."""
        return not self._items


class LinkedQueue:
    """Queue on linked nodes with head and tail."""

    def __init__(self) -> None:
        """Create an empty queue."""
        self._head: ListNode | None = None
        self._tail: ListNode | None = None
        self._size = 0

    def enqueue(self, value: int) -> None:
        """Add at the back."""
        node = ListNode(value)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def dequeue(self) -> int:
        """Remove and return the oldest value."""
        value = self.peek()
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return value

    def peek(self) -> int:
        """Return the oldest value."""
        if self._head is None:
            raise IndexError("peek from an empty queue")
        return self._head.value

    def __len__(self) -> int:
        """Return the number of values."""
        return self._size

    def is_empty(self) -> bool:
        """Return True when nothing is waiting."""
        return self._head is None


class DequeQueue:
    """Queue on collections.deque."""

    def __init__(self) -> None:
        """Create an empty queue."""
        self._items: deque[int] = deque()

    def enqueue(self, value: int) -> None:
        """Add at the back."""
        self._items.append(value)

    def dequeue(self) -> int:
        """Remove and return the oldest value."""
        return self._items.popleft()

    def peek(self) -> int:
        """Return the oldest value."""
        return self._items[0]

    def __len__(self) -> int:
        """Return the number of values."""
        return len(self._items)

    def is_empty(self) -> bool:
        """Return True when nothing is waiting."""
        return not self._items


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
        if self.is_full():
            raise OverflowError("queue is full")
        self._slots[(self._head + self._size) % len(self._slots)] = value
        self._size += 1

    def dequeue(self) -> int:
        """Remove and return the oldest value."""
        value = self.peek()
        self._slots[self._head] = None
        self._head = (self._head + 1) % len(self._slots)
        self._size -= 1
        return value

    def peek(self) -> int:
        """Return the oldest value."""
        if self._size == 0:
            raise IndexError("peek from an empty queue")
        return self._slots[self._head]

    def __len__(self) -> int:
        """Return the number of values."""
        return self._size

    def is_empty(self) -> bool:
        """Return True when nothing is waiting."""
        return self._size == 0

    def is_full(self) -> bool:
        """Return True when no slot is free."""
        return self._size == len(self._slots)


def front_removal_shifts(n: int) -> int:
    """Return the element moves needed to drain an n-item list with pop(0)."""
    if n < 0:
        raise ValueError("n must not be negative")
    return n * (n - 1) // 2


if __name__ == "__main__":
    ring = RingQueue(2)
    ring.enqueue(1)
    ring.enqueue(2)
    print(ring.dequeue(), ring.is_full(), front_removal_shifts(4))
