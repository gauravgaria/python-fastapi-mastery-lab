"""D05.L01: A stack three ways

Level: Beginner   Estimated time: 35 minutes   Priority: A
Prerequisites: D04.L01
Concept note: dsa/concepts/d05_stacks.md

Objective: implement last-in-first-out behaviour on a list, on collections.deque and on linked
nodes, then compare them.

Contract for ListStack, DequeStack and LinkedStack:
- push(value), pop() -> value, peek() -> value
- len(stack) and is_empty()
- pop and peek on an empty stack raise IndexError

Examples: push 1, push 2: peek() -> 2, pop() -> 2, pop() -> 1
Edge cases: underflow, interleaved push and pop, using a stack again after emptying it.
Complexity target: every operation O(1) (amortized for the list).

Run the tests:
    uv run pytest tests/dsa/d05/test_d05_l01_stack_implementations.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d05_stacks.d05_l01_stack_implementations
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D05.L01 1
"""

from collections import deque

from dsa.shared import ListNode


class ListStack:
    """Stack on a list; the end of the list is the top."""

    def __init__(self) -> None:
        """Create an empty stack."""
        self._items: list[int] = []

    def push(self, value: int) -> None:
        """Put a value on top."""
        # TODO: one list method
        raise NotImplementedError("D05.L01 ListStack.push: not implemented yet")

    def pop(self) -> int:
        """Remove and return the top value."""
        # TODO: what does list.pop do when empty?
        raise NotImplementedError("D05.L01 ListStack.pop: not implemented yet")

    def peek(self) -> int:
        """Return the top value without removing it."""
        # TODO: a negative index
        raise NotImplementedError("D05.L01 ListStack.peek: not implemented yet")

    def __len__(self) -> int:
        """Return the number of values."""
        # TODO: delegate
        raise NotImplementedError("D05.L01 ListStack.__len__: not implemented yet")

    def is_empty(self) -> bool:
        """Return True when there is nothing to pop."""
        # TODO: delegate
        raise NotImplementedError("D05.L01 ListStack.is_empty: not implemented yet")


class DequeStack:
    """Stack on a deque; the right end is the top."""

    def __init__(self) -> None:
        """Create an empty stack."""
        self._items: deque[int] = deque()

    def push(self, value: int) -> None:
        """Put a value on top."""
        # TODO: add on the right
        raise NotImplementedError("D05.L01 DequeStack.push: not implemented yet")

    def pop(self) -> int:
        """Remove and return the top value."""
        # TODO: remove from the same side
        raise NotImplementedError("D05.L01 DequeStack.pop: not implemented yet")

    def peek(self) -> int:
        """Return the top value without removing it."""
        # TODO: a negative index
        raise NotImplementedError("D05.L01 DequeStack.peek: not implemented yet")

    def __len__(self) -> int:
        """Return the number of values."""
        # TODO: delegate
        raise NotImplementedError("D05.L01 DequeStack.__len__: not implemented yet")

    def is_empty(self) -> bool:
        """Return True when there is nothing to pop."""
        # TODO: delegate
        raise NotImplementedError("D05.L01 DequeStack.is_empty: not implemented yet")


class LinkedStack:
    """Stack on linked nodes; the head node is the top."""

    def __init__(self) -> None:
        """Create an empty stack."""
        self._top: ListNode | None = None
        self._size = 0

    def push(self, value: int) -> None:
        """Put a value on top."""
        # TODO: the new node points at the old top
        raise NotImplementedError("D05.L01 LinkedStack.push: not implemented yet")

    def pop(self) -> int:
        """Remove and return the top value."""
        # TODO: check for empty first, then move the top down
        raise NotImplementedError("D05.L01 LinkedStack.pop: not implemented yet")

    def peek(self) -> int:
        """Return the top value without removing it."""
        # TODO: raise IndexError yourself
        raise NotImplementedError("D05.L01 LinkedStack.peek: not implemented yet")

    def __len__(self) -> int:
        """Return the number of values."""
        # TODO: a maintained counter
        raise NotImplementedError("D05.L01 LinkedStack.__len__: not implemented yet")

    def is_empty(self) -> bool:
        """Return True when there is nothing to pop."""
        # TODO: look at the top
        raise NotImplementedError("D05.L01 LinkedStack.is_empty: not implemented yet")


if __name__ == "__main__":
    stack = ListStack()
    stack.push(1)
    stack.push(2)
    print(stack.pop(), stack.peek())
