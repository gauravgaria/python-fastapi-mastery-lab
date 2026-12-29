"""D05.Q02: Balanced bracket sequences (reference solution)

Invariant: the stack holds the openers that are still waiting, in order; the top is the only one
the next closer may match.

Dry run "([)]": push (, push [, then ) does not match [ -> False.

Brute force: repeatedly delete adjacent pairs "()", "[]", "{}" until nothing changes: O(n^2).

Complexity: O(n) time, O(n) space. Java comparison: Deque<Character> and a Map of pairs.
Use in practice: a cheap structural check before parsing model-generated JSON. It does not
understand strings or escapes, so it never replaces a real parser.

Run the tests:
    uv run pytest tests/dsa/d05/test_d05_q02_balanced_brackets.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d05_stacks.d05_q02_balanced_brackets
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text: str) -> bool:
    """Return True if the brackets in `text` are properly nested."""
    stack: list[str] = []
    for char in text:
        if char in PAIRS.values():
            stack.append(char)
        elif char in PAIRS and (not stack or stack.pop() != PAIRS[char]):
            return False
    return not stack


def _brute_force(text: str) -> bool:
    brackets = "".join(char for char in text if char in "()[]{}")
    previous = None
    while brackets != previous:
        previous = brackets
        brackets = brackets.replace("()", "").replace("[]", "").replace("{}", "")
    return not brackets


if __name__ == "__main__":
    print(is_balanced("([]{})"), is_balanced("([)]"))
