# D06: Queues and deque

A queue is first in, first out. `collections.deque` offers O(1) operations at both ends.

## D06.L01: Implementations and the ring buffer

**Idea.** Add at the back, remove at the front. A ring buffer reuses a fixed array by wrapping
indexes with `%`.

```python
line = deque()
line.append("first")
line.popleft()
```

**Complexity.** deque, linked and ring: O(1). `list.pop(0)` is O(n).
**Limitations.** These classes are not thread-safe blocking queues; see `queue.Queue` and
`asyncio.Queue`, and P08.05 for durable queues.

## D06.Q01: Queue from two stacks

Pour the input stack into the output stack only when the output is empty. Amortized O(1); a
single dequeue can be O(n).

## D06.Q02: Reverse the first k

Stack the first k, re-enqueue them, rotate the rest. O(n) time, O(k) space.

## D06.Q03: Alternating batch service

Deque simulation with a direction flag. O(n). The starting end and the partial-batch rule are
part of the contract.
