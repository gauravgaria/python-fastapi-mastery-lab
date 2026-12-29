# D01: Complexity and Python problem-solving

## D01.L01: Counting operations

**Idea.** Pick the operation that dominates, then ask how its count grows with the input size n.

| Notation | Meaning |
| --- | --- |
| O(f) | grows no faster than f (upper bound) |
| Ω(f) | grows no slower than f (lower bound) |
| Θ(f) | both: the tight bound |

Best, average and worst case describe **which input** you get. O, Ω and Θ describe **how a count
grows**. They are independent: the worst case of linear search is Θ(n).

**Example.** A loop over n items does n units of work. A loop inside a loop over the same items
does about n²: doubling n quadruples the work.

**Space.** Auxiliary space is extra memory; total space also includes the input. Recursion uses
stack space proportional to its depth, not to its number of calls.

**Amortized cost** averages over a sequence of operations. `list.append` is amortized O(1): an
occasional resize is paid for by the many cheap appends before it.

**Limitations.** Big-O hides constants. For small n a simple quadratic loop can beat a clever
O(n log n) one. In ML pipelines, input size decides feasibility: an all-pairs step over a million
embeddings is 10¹² operations.

## D01.L02: Input parsing and idioms

**Idea.** Keep problem logic in pure functions and let a thin `main` read standard input.

```python
count, *rest = "3 4 1 7".split()  # unpacking
for position, name in enumerate(names, start=1):
    ...
for name, score in zip(names, scores, strict=True):
    ...
```

**Complexity.** Parsing and aggregation are O(n); `sorted` is O(n log n).

**Limitations.** `sys.stdin.read()` loads all input into memory; stream line by line for large
files (see P03.04). Syntax basics are in P01.01, P01.04 and P02.01.
