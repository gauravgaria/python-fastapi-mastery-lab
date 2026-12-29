# D10: Hashing

A hash function maps a key to a number; the number picks a slot. Different keys can share a
slot (a **collision**), and the table must still compare keys.

## D10.L01: Building a hash table

**Idea.** Chaining keeps a list per bucket. Open addressing probes other slots and marks
deletions with a tombstone. The **load factor** (items / slots) is kept low by resizing.

```text
slots: [a] [b] [c]      remove b -> [a] [deleted] [c]   c is still reachable
```

**Complexity.** Average O(1), worst O(n).
**Limitations.** Educational only: use `dict`. CPython's dict uses open addressing with a
perturbed probe sequence, not chaining. `hash()` of str differs between processes.

## D10.L02: dict, set, Counter, defaultdict

**Idea.** Membership, counting and grouping in one pass.

```python
Counter("banana")  # {'a': 3, 'n': 2, 'b': 1}
groups = defaultdict(list)
cache.setdefault(key, value)
```

**Complexity.** Average O(1) per operation. **Limitations.** Keys must be hashable and should
not change while stored; an unbounded cache is a memory leak.

## D10.Q01: First non-repeating character

Count, then scan in order. O(n). Works on code points, not on combined characters.

## Reused from the coding problems

- Character count: [C08](../../coding_problems/questions/c08_frequency_map.py)
- Two Sum: [C14](../../coding_problems/questions/c14_two_sum.py)
