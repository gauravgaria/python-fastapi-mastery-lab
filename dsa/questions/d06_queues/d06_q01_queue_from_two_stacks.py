"""D06.Q01: A queue built from two stacks

Level: Intermediate   Estimated time: 20 minutes   Priority: A
Prerequisites: D05.L01, D06.L01
Concept note: dsa/concepts/d06_queues.md

Objective: get FIFO order from two LIFO stacks and reason about amortized cost.

Contract for TwoStackQueue: enqueue, dequeue, peek and len; dequeue and peek on empty raise
IndexError. Use only append and pop() on the two lists (no pop(0), no insert, no slicing).
Add 1 to `self.moves` every time an item moves from one stack to the other.
Examples: enqueue 1, 2: dequeue() -> 1; enqueue 3: dequeue() -> 2, dequeue() -> 3
Edge cases: underflow, interleaved operations.
Complexity target: amortized O(1) per operation.

Run the tests:
    uv run pytest tests/dsa/d06/test_d06_q01_queue_from_two_stacks.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d06_queues.d06_q01_queue_from_two_stacks
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D06.Q01 1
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
        # TODO: your solution (stuck? see the hint command at the top of this file)
        raise NotImplementedError("D06.Q01 TwoStackQueue.enqueue: not implemented yet")

    def dequeue(self) -> int:
        """Remove and return the oldest value."""
        # TODO: your solution (stuck? see the hint command at the top of this file)
        raise NotImplementedError("D06.Q01 TwoStackQueue.dequeue: not implemented yet")

    def peek(self) -> int:
        """Return the oldest value."""
        # TODO: your solution (stuck? see the hint command at the top of this file)
        raise NotImplementedError("D06.Q01 TwoStackQueue.peek: not implemented yet")

    def __len__(self) -> int:
        """Return the number of values."""
        # TODO: your solution (stuck? see the hint command at the top of this file)
        raise NotImplementedError("D06.Q01 TwoStackQueue.__len__: not implemented yet")


if __name__ == "__main__":
    queue = TwoStackQueue()
    queue.enqueue(1)
    queue.enqueue(2)
    print(queue.dequeue(), len(queue))
