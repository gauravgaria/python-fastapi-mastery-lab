# D09: Recursion

A recursive function needs a **base case** and a **recursive case** that moves towards it.
CPython limits the call depth and does not optimise tail calls.

## D09.L01: The call stack

**Idea.** Each pending call keeps its own frame. Code before the recursive call runs on the way
down; code after it runs on the way back up.

```text
call_trace(2): enter 2 -> enter 1 -> base 0 -> exit 1 -> exit 2
```

**Complexity.** Time follows the size of the recursion tree; space follows its depth.
**Limitations.** Deep input raises RecursionError; use an explicit stack.

## D09.Q01: Descending sequence

Record, then recurse on a smaller n. O(n) depth. Keep printing outside the pure function.

## D09.Q02: Sum of the first n

Recursion O(n) space, loop O(1) space, formula O(1) time. Only the recursion is depth limited.

## D09.Q03: Count digits

`n // 10` removes the last digit. O(d). Negative floor division rounds down, so take `abs`
first.

## D09.Q04: Exponentiation

Square the half result: O(log n). Negative exponents are the reciprocal; floats accumulate
rounding error.
