# Pattern: binary search for a boundary or an answer

**Trigger clues.** "First", "last", "minimum feasible", "maximise the minimum", with sorted data
or a yes/no test that changes only once.

**Invariant.** The boundary lies inside `[low, high]`; the test is monotonic.

**Dry run.** Days feasibility `no no no yes yes`: search for the first yes.

**Baseline.** Try every candidate answer in order.

**Optimized.** O(log range) tests, each usually O(n).

**Failure modes.** A test that is not monotonic; the lower middle with `low = mid` loops
forever; forgetting the impossible case.

## D11.Q14: First and last position

Two boundary searches. O(log n). Requires sorted data.

## D11.Q15: Earliest group day

Search the day; count adjacent groups greedily. O(n log D).

## D11.Q16: Maximise the minimum distance

Search the distance; place greedily. O(n log n + n log R).
