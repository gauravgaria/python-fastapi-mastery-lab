"""D06.Q02: Reverse the first k items of a queue (reference solution)

Idea, in three phases:
1. dequeue k items onto a stack;
2. pop the stack back to the rear of the queue (they arrive reversed);
3. rotate the other n - k items from front to back so they follow the reversed block.

Dry run [1,2,3,4,5], k=3: stack [1,2,3], queue [4,5] -> [4,5,3,2,1] -> rotate 2 -> [3,2,1,4,5].

Complexity: O(n) time, O(k) extra space. Java comparison: Queue plus Deque as a stack.

Run the tests:
    uv run pytest tests/dsa/d06/test_d06_q02_reverse_first_k.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d06_queues.d06_q02_reverse_first_k
"""

from collections import deque


def reverse_first_k(queue: deque[int], k: int) -> None:
    """Reverse the first `k` items of `queue` in place."""
    if not 0 <= k <= len(queue):
        raise ValueError(f"k must be between 0 and {len(queue)}")
    remaining = len(queue) - k
    stack = [queue.popleft() for _ in range(k)]
    while stack:
        queue.append(stack.pop())
    for _ in range(remaining):
        queue.append(queue.popleft())


if __name__ == "__main__":
    waiting = deque([1, 2, 3, 4, 5])
    reverse_first_k(waiting, 3)
    print(list(waiting))
