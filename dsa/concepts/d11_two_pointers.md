# Pattern: two pointers

**Trigger clues.** Sorted data, pairs or triplets, or rewriting a list in place.

**Invariant.** Everything outside the two pointers has been settled and need not be revisited.

**Dry run.** `[1, 2, 4, 7]`, target 9: 1+7 is small, move left; 2+7 matches.

**Baseline.** Try every pair: O(n²).

**Optimized.** Move one pointer per step: O(n) after sorting.

**Failure modes.** Applying it to unsorted data; `left <= right` reusing one item; not skipping
duplicates.

## D11.Q03: Deduplicate sorted data in place

Read and write pointers. O(n) time, O(1) space. Requires sorted input. Variant of
[C05](../../coding_problems/questions/c05_remove_duplicates.py).

## D11.Q04: Zero-sum triplets

Fix one value and run two pointers on the rest. O(n²) time. The output itself can be quadratic.

## D11.Q05: Two Sum on sorted input

Ends move inwards. O(n) time, O(1) space. Variant of
[C14](../../coding_problems/questions/c14_two_sum.py), which keeps original positions of
unsorted data with a dictionary.
