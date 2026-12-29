"""D06.Q02: Reverse the first k items of a queue

Level: Intermediate   Estimated time: 25 minutes   Priority: B
Prerequisites: D05.L01, D06.L01
Concept note: dsa/concepts/d06_queues.md

Objective: combine a stack with queue rotation.

Contract: reverse the first `k` items of the deque in place, keeping the order of the rest, and
return None. Raise ValueError (changing nothing) unless 0 <= k <= len(queue). Treat the deque
as a queue: popleft and append, plus one stack of your own.
Examples: [1,2,3,4,5], k=3 -> [3,2,1,4,5]
Edge cases: k = 0, k = 1, k = len(queue), empty queue with k = 0.
Complexity target: O(n) time, O(k) space.

Run the tests:
    uv run pytest tests/dsa/d06/test_d06_q02_reverse_first_k.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d06_queues.d06_q02_reverse_first_k
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D06.Q02 1
"""

from collections import deque


def reverse_first_k(queue: deque[int], k: int) -> None:
    """Reverse the first `k` items of `queue` in place."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D06.Q02 reverse_first_k: not implemented yet")


if __name__ == "__main__":
    waiting = deque([1, 2, 3, 4, 5])
    reverse_first_k(waiting, 3)
    print(list(waiting))
