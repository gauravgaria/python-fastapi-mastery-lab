# Pattern: greedy

**Trigger clues.** Choose the most, the fewest or the furthest, where a locally best choice can
be shown never to hurt.

**Invariant.** The choices made so far can still be extended to an optimal solution.

**Dry run.** Intervals `(1,10) (2,3) (4,5)`: earliest end takes (2,3) and (4,5), two intervals.

**Baseline.** Try all subsets or all paths: exponential.

**Optimized.** Often sort once and sweep: O(n log n), or a single O(n) pass.

**Failure modes.** A plausible rule that is wrong (earliest start, shortest first). Always give
an exchange argument or test against brute force.

## D11.Q17: Non-overlapping intervals

Earliest end first. O(n log n). Unweighted only: weighted intervals need dynamic programming.

## D11.Q18: Minimum platforms

Sweep sorted arrivals and departures. O(n log n). The tie rule changes the answer.

## D11.Q19: Reach the end

Track the furthest reachable index. O(n). It does not give the fewest jumps.
