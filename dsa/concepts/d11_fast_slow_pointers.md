# Pattern: fast and slow pointers

**Trigger clues.** "Cycle", "middle", or a sequence produced by repeatedly applying one step,
with an O(1) space requirement.

**Invariant.** Inside a cycle the gap between the pointers changes by one each round, so they
meet.

**Dry run.** `1 -> 2 -> 3 -> 2`: (slow, fast) = (2, 3), (3, 3): met.

**Baseline.** Remember visited nodes in a set: O(n) space.

**Optimized.** Floyd's two speeds: O(n) time, O(1) space.

**Failure modes.** Comparing values instead of node identity; not checking `fast.next`;
comparing before the first move.

## D11.Q06: Cycle detection

Meet means cycle, None means no cycle. O(n), O(1).

## D11.Q07: Cycle entry

Restart one pointer at the head and step both by one; they meet at the entry.

## D11.Q08: Repeated number

Indexes and values form a functional graph whose cycle entry is the answer. O(n) time, O(1)
space. Valid only for n+1 values in 1..n with one repeated number; general duplicate detection
is [C07](../../coding_problems/questions/c07_find_duplicates.py).
