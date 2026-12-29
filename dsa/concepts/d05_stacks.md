# D05: Stacks

A stack is last in, first out. Only the top is accessible.

## D05.L01: Three implementations

**Idea.** Use one end of a `list` or `deque`, or the head of a linked list.

```python
stack = []
stack.append(1)
stack.pop()
```

**Complexity.** push, pop, peek O(1). **Limitations.** None of the three is bounded or
synchronised; `queue.LifoQueue` is the thread-safe option.

## D05.Q01: Reverse with a stack

Push all, pop all. O(n) time and space. Idiomatic code uses a slice instead; this is a variant
of [C01](../../coding_problems/questions/c01_reverse_string.py).

## D05.Q02: Balanced brackets

The latest open bracket must close first, which is exactly stack order. O(n) time and space.
It does not understand quoted strings or escapes.

## D05.Q03: Undo and redo

Two stacks of operations. Each operation stores enough to be inverted. Time and space
proportional to the changed text. A real editor also bounds the history size.
