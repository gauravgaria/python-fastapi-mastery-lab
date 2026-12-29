# Pattern: hashing

**Trigger clues.** "Have I seen this?", frequencies, grouping, or matching one item to another.

**Invariant.** The table summarises exactly the items processed so far.

**Dry run.** Isomorphism of `ab` and `aa`: forward a→a, b→a; backward a→a then a→b conflicts.

**Baseline.** Search the list again for every item: O(n²).

**Optimized.** One pass with dict, set or Counter: average O(n) time, O(n) space.

**Failure modes.** Unhashable keys; relying on set iteration order; assuming worst-case O(1).

## D11.Q12: Top-k frequent

Count, then select with `heapq.nsmallest` on `(-count, item)`. O(n + d log k). Ties need an
explicit rule.

## D11.Q13: Isomorphic strings

Two maps keep the mapping one-to-one. O(n). Compares code points.

Anagram checking is [C04](../../coding_problems/questions/c04_anagram.py).
