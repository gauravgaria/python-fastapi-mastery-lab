"""D06.Q03: Serve a line from both ends in batches (reference solution)

Idea: copy the line into a deque and flip between popleft and pop after each batch.
`min(batch, len(line))` handles the partial last group.

Dry run [1..7], batch 2: front 1,2; back 7,6; front 3,4; back 5.

Complexity: O(n) time and space; using a list with pop(0) would be O(n^2).
Java comparison: Deque.pollFirst and pollLast.

Run the tests:
    uv run pytest tests/dsa/d06/test_d06_q03_alternating_batch_service.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d06_queues.d06_q03_alternating_batch_service
"""

from collections import deque
from collections.abc import Sequence


def service_order[T](items: Sequence[T], batch: int) -> list[T]:
    """Return the items in the order they are served."""
    if batch < 1:
        raise ValueError("batch must be at least 1")
    line = deque(items)
    served: list[T] = []
    from_front = True
    while line:
        for _ in range(min(batch, len(line))):
            served.append(line.popleft() if from_front else line.pop())
        from_front = not from_front
    return served


def last_served[T](items: Sequence[T], batch: int) -> T:
    """Return the item served last."""
    order = service_order(items, batch)
    if not order:
        raise ValueError("nobody is waiting")
    return order[-1]


if __name__ == "__main__":
    print(service_order([1, 2, 3, 4, 5, 6, 7], 2), last_served([1, 2, 3, 4, 5, 6, 7], 2))
