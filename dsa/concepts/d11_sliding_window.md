# Pattern: sliding window

**Trigger clues.** "Contiguous", "substring" or "subarray" together with a fixed length, or a
condition that can be updated as items enter and leave.

**Invariant.** The window state (a sum, counts) describes exactly the items between two indexes.

**Dry run.** `[2, 1, 5, 1]`, size 3: sum 8, then add 1 and drop 2 to get 7.

**Baseline.** Recompute every window: O(n·w).

**Optimized.** Update the state by the item that enters and the item that leaves: O(n) time,
O(1) or O(k) space.

**Failure modes.** Off-by-one window edges; forgetting to remove zero counts; using a variable
window for sums with negative numbers, where growing does not behave monotonically.

## D11.Q01: Fixed-window maximum sum

One running sum. O(n) time, O(1) space. Undefined when the window is larger than the input.

## D11.Q02: Anagram windows

A frequency table per window compared with the pattern's table. O(n·k) for k distinct pattern
characters. Longest substring without repeats, the variable-window classic, is
[C18](../../coding_problems/questions/c18_longest_unique_substring.py); `len()` of its result
gives the length.
