"""D06.Q01: A queue built from two stacks (reference solution)

Idea: push onto `inbox`. To remove, pop from `outbox`; only when `outbox` is empty, pour the
whole inbox into it, which reverses the order.

Amortized analysis: each item is pushed to inbox once, moved once and popped from outbox once,
so m operations cost O(m) in total, although one dequeue can cost O(n).

Common mistake: moving items while outbox still has some, which breaks the order.
Java comparison: the same with two ArrayDeques.

Run the tests:
    uv run pytest tests/dsa/d06/test_d06_q01_queue_from_two_stacks.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d06_queues.d06_q01_queue_from_two_stacks
"""


class TwoStackQueue:
    """FIFO queue made of two stacks."""

    def __init__(self) -> None:
        """Create the two stacks and the move counter."""
        self._inbox: list[int] = []
        self._outbox: list[int] = []
        self.moves = 0

    def enqueue(self, value: int) -> None:
        """Add at the back."""
        self._inbox.append(value)

    def dequeue(self) -> int:
        """Remove and return the oldest value."""
        self.peek()
        return self._outbox.pop()

    def peek(self) -> int:
        """Return the oldest value."""
        if not self._outbox:
            while self._inbox:
                self._outbox.append(self._inbox.pop())
                self.moves += 1
        if not self._outbox:
            raise IndexError("peek from an empty queue")
        return self._outbox[-1]

    def __len__(self) -> int:
        """Return the number of values."""
        return len(self._inbox) + len(self._outbox)


if __name__ == "__main__":
    queue = TwoStackQueue()
    queue.enqueue(1)
    queue.enqueue(2)
    print(queue.dequeue(), len(queue))
