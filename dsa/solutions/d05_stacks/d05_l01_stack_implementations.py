"""D05.L01: A stack three ways (reference solution)

Idea: only one end is ever used.
- list: append and pop() at the end are amortized O(1); never use pop(0) for a stack.
- deque: O(1) appends and pops in blocks, with no large reallocation.
- linked nodes: push and pop rebind the top reference; true O(1), but one object per item.

In CPython the list is normally the fastest and is the idiomatic choice.
pop() on an empty list or deque already raises IndexError; the linked version must do it
itself.

Java comparison: ArrayDeque is the usual stack; the legacy Stack class is synchronized.

Run the tests:
    uv run pytest tests/dsa/d05/test_d05_l01_stack_implementations.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d05_stacks.d05_l01_stack_implementations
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
        self._items.append(value)

    def pop(self) -> int:
        """Remove and return the top value."""
        return self._items.pop()

    def peek(self) -> int:
        """Return the top value without removing it."""
        return self._items[-1]

    def __len__(self) -> int:
        """Return the number of values."""
        return len(self._items)

    def is_empty(self) -> bool:
        """Return True when there is nothing to pop."""
        return not self._items


class DequeStack:
    """Stack on a deque; the right end is the top."""

    def __init__(self) -> None:
        """Create an empty stack."""
        self._items: deque[int] = deque()

    def push(self, value: int) -> None:
        """Put a value on top."""
        self._items.append(value)

    def pop(self) -> int:
        """Remove and return the top value."""
        return self._items.pop()

    def peek(self) -> int:
        """Return the top value without removing it."""
        return self._items[-1]

    def __len__(self) -> int:
        """Return the number of values."""
        return len(self._items)

    def is_empty(self) -> bool:
        """Return True when there is nothing to pop."""
        return not self._items


class LinkedStack:
    """Stack on linked nodes; the head node is the top."""

    def __init__(self) -> None:
        """Create an empty stack."""
        self._top: ListNode | None = None
        self._size = 0

    def push(self, value: int) -> None:
        """Put a value on top."""
        self._top = ListNode(value, self._top)
        self._size += 1

    def pop(self) -> int:
        """Remove and return the top value."""
        value = self.peek()
        self._top = self._top.next
        self._size -= 1
        return value

    def peek(self) -> int:
        """Return the top value without removing it."""
        if self._top is None:
            raise IndexError("peek from an empty stack")
        return self._top.value

    def __len__(self) -> int:
        """Return the number of values."""
        return self._size

    def is_empty(self) -> bool:
        """Return True when there is nothing to pop."""
        return self._top is None


if __name__ == "__main__":
    stack = ListStack()
    stack.push(1)
    stack.push(2)
    print(stack.pop(), stack.peek())
