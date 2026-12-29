# Pattern: prefix sums

**Trigger clues.** Many range sums, or counting subarrays by a property of their sum,
especially with negative values.

**Invariant.** `sum(values[j:i]) == prefix[i] - prefix[j]`, so a range question becomes a
question about pairs of prefixes.

**Dry run.** `[1, 1, 1]`, target 2: prefixes 0,1,2,3; pairs (0,2) and (1,3).

**Baseline.** Add up every range: O(n²).

**Optimized.** One pass with a dictionary of earlier prefixes: O(n) time and space.

**Failure modes.** Forgetting the empty prefix; recording the current prefix before looking up;
negative remainders in languages where `%` keeps the sign.

## D11.Q09: Subarrays with a target sum

Count earlier prefixes equal to `total - target`. O(n).

## D11.Q10: Equal zeros and ones

Balance +1/-1; keep the first index of each balance. O(n).

## D11.Q11: Sums divisible by k

Count equal remainders. O(n) time, O(min(n, k)) space. Requires a positive divisor.
