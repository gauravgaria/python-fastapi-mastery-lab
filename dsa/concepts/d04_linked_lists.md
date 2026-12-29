# D04: Linked lists

A linked list is a chain of node objects. Python variables hold references, so "moving a
pointer" means rebinding a reference. There is no manual memory management.

| Operation | Python list | Singly linked | Doubly linked |
| --- | --- | --- | --- |
| Index k | O(1) | O(k) | O(min(k, n-k)) |
| Add at front | O(n) | O(1) | O(1) |
| Add at end | amortized O(1) | O(1) with tail | O(1) |
| Delete a known node | O(n) | O(n), needs predecessor | O(1) |

## D04.L01: Singly linked list

**Idea.** Track head, tail and size. **Example.** `head -> [1] -> [2] -> None`.
**Complexity.** Ends O(1) for adding, O(n) for searching.
**Limitations.** No backward movement; poor memory locality compared with a list.

## D04.L02: Circular singly linked list

**Idea.** The tail points back to the head, so there is no None to stop at.
**Complexity.** As D04.L01. **Limitations.** A wrong termination condition loops forever.

## D04.L03: Doubly linked list

**Idea.** Each node also knows its predecessor. **Example.** `None <- [1] <-> [2] -> None`.
**Complexity.** Removing a known node is O(1).
**Limitations.** One more reference per node and twice the link updates.

## D04.L04: Circular doubly linked list

**Idea.** Both directions wrap around: `head.prev` is the tail.
**Complexity.** As D04.L03. **Limitations.** Most invariants to break; verify both directions.

## D04.Q01: Middle node

Two references at different speeds. O(n) time, O(1) space. The even-length policy is part of
the contract, not a property of linked lists.

## D04.Q02: Count a circular list

Walk until the head is seen again, by identity. O(n) time, O(1) space. Assumes the cycle
closes at the head.

## D04.Q03: Sum of values

Traverse and accumulate. O(n) time, O(1) space. Recursion is limited by stack depth.

## D04.Q04: Minimum and maximum

Two running results in one pass. O(n) time, O(1) space. Undefined for an empty list.
