"""D06.Q03: Serve a line from both ends in batches

Level: Intermediate   Estimated time: 25 minutes   Priority: B
Prerequisites: D06.L01
Concept note: dsa/concepts/d06_queues.md

Objective: simulate a double-ended queue with a precise service rule.

Contract: items wait in a line. Serve up to `batch` items from the front, then up to `batch`
from the back (the rearmost first), and keep alternating, starting with the front, until the
line is empty. The last batch may be partial.
- service_order returns all items in the order served; an empty line gives []
- last_served returns the final item; an empty line raises ValueError
- batch < 1 raises ValueError in both
The input must not be modified.
Examples: [1,2,3,4,5,6,7], batch 2 -> order [1,2,7,6,3,4,5]; last served 5
Edge cases: batch larger than the line, partial final group, one item.
Complexity target: O(n) time and space.

Run the tests:
    uv run pytest tests/dsa/d06/test_d06_q03_alternating_batch_service.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d06_queues.d06_q03_alternating_batch_service
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D06.Q03 1
"""

from collections import deque
from collections.abc import Sequence


def service_order[T](items: Sequence[T], batch: int) -> list[T]:
    """Return the items in the order they are served."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D06.Q03 service_order: not implemented yet")


def last_served[T](items: Sequence[T], batch: int) -> T:
    """Return the item served last."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D06.Q03 last_served: not implemented yet")


if __name__ == "__main__":
    print(service_order([1, 2, 3, 4, 5, 6, 7], 2), last_served([1, 2, 3, 4, 5, 6, 7], 2))
