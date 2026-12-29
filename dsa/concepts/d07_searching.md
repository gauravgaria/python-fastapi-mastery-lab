# D07: Searching

## D07.L01: Linear search

**Idea.** Look at items one by one. **Example.** Finding 7 in `[3, 7, 1]` takes 2 comparisons.
**Complexity.** O(n) time, O(1) space.
**Limitations.** For many lookups on the same data, build a set or dict once instead.

## D07.L02: Binary search

**Idea.** In sorted data, one comparison with the middle discards half the range.

```python
from bisect import bisect_left

bisect_left([1, 3, 3, 5], 3)  # 1
```

**Complexity.** O(log n) time; recursion adds O(log n) stack.
**Limitations.** Requires sorted input and O(1) indexing, so it does not suit linked lists.
Wrong boundary updates cause infinite loops.

## D07.L03: Exponential search

**Idea.** Probe 1, 2, 4, 8 … until the target is passed, then binary search that window.
**Complexity.** O(log i) for a target at position i.
**Limitations.** Still needs sorted data; gains little when targets are spread evenly.
