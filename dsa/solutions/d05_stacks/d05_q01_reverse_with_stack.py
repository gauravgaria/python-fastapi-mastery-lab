"""D05.Q01: Reverse text using an explicit stack (reference solution)

Idea: push every character, then pop until empty; the last one in is the first one out.
Collect into a list and join once, instead of concatenating strings in the loop.

Complexity: O(n) time and space. In real code write text[::-1].
Java comparison: Deque<Character> with push and pop.

Run the tests:
    uv run pytest tests/dsa/d05/test_d05_q01_reverse_with_stack.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d05_stacks.d05_q01_reverse_with_stack
"""


def reverse_with_stack(text: str) -> str:
    """Reverse `text` with an explicit stack."""
    stack = list(text)
    popped = []
    while stack:
        popped.append(stack.pop())
    return "".join(popped)


if __name__ == "__main__":
    print(reverse_with_stack("interview"))
