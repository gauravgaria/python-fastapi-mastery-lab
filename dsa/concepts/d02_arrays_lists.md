# D02: Arrays and lists

## D02.L01: List versus array

**Idea.** Both are contiguous and growable. A `list` stores references to any objects;
`array.array` stores raw values of one type, so it is smaller and rejects other types.

```python
from array import array

array("q", [1, 2, 3])  # signed 64-bit integers
```

**Complexity.** Indexing O(1); append amortized O(1); insert or delete in the middle O(n);
slicing O(k).

**Limitations.** `array` has no element-wise arithmetic. NumPy adds vectorised operations over
typed buffers (and is what ML code uses), but these exercises do not need it.

## D02.Q01: Maximum without max

Carry the best value seen so far. O(n) time, O(1) space. An empty sequence has no maximum, so
the contract makes it an error rather than inventing a value.

## D02.Q02: Count occurrences

A running total over one pass. O(n) time, O(1) space. For many different targets, count once
into a dictionary instead (C08).

## D02.Q03: Reverse in place

Two indexes move towards each other and swap. O(n) time, O(1) space. It mutates the caller's
list; use a reversed copy when the original must survive.

## Reused from the coding problems

Removing duplicates while keeping order is [C05](../../coding_problems/questions/c05_remove_duplicates.py).
C05 returns a new list and accepts unsorted input; D11.Q03 is the in-place variant for sorted
data.
