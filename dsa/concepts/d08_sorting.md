# D08: Sorting

In real code use `sorted(items, key=...)` or `items.sort()`: stable, O(n log n), and fast on
partly ordered data. The exercises exist to practise invariants.

## D08.L01: Bubble, selection, insertion

**Idea.** Each grows a sorted region one item at a time.
**Example.** Insertion sort on `[2, 3, 1]`: `1` moves left past `3` and `2`.
**Complexity.** O(n²) worst case, O(1) space; bubble and insertion are O(n) on sorted input.
**Limitations.** Impractical for large inputs. Selection sort is not stable.

## D08.L02: Merge sort and quicksort

**Idea.** Divide, solve the halves, combine. Merge sort does the work while combining;
quicksort does it while partitioning. Read D09.L01 first.
**Complexity.** Merge: Θ(n log n), O(n) space. Quick: average O(n log n), worst O(n²).
**Limitations.** Slicing in merge sort copies; recursion depth matters in CPython.

## D08.L03: Counting sort

**Idea.** Count each key, then rebuild in key order.

```text
values [3, 0, 3, 1] -> counts [1, 1, 0, 2] -> [0, 1, 3, 3]
```

**Complexity.** O(n + k) time and space.
**Limitations.** Only for small, bounded, non-negative integer keys. Memory follows the range.
