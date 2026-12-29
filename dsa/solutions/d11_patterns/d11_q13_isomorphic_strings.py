"""D11.Q13: Isomorphic strings (reference solution)

Idea: a bijection needs both directions. A forward map alone accepts ("ab", "aa"), where two
different characters map to "a".

Alternative: the strings are isomorphic exactly when len(set(zip(a, b))) equals both
len(set(a)) and len(set(b)) and the lengths match.

Complexity: O(n) time, O(k) space for k distinct characters.
Java comparison: two HashMaps.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q13_isomorphic_strings.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q13_isomorphic_strings
"""


def is_isomorphic(first: str, second: str) -> bool:
    """Return True if a one-to-one character mapping turns `first` into `second`."""
    if len(first) != len(second):
        return False
    forward: dict[str, str] = {}
    backward: dict[str, str] = {}
    for a, b in zip(first, second, strict=True):
        if forward.setdefault(a, b) != b or backward.setdefault(b, a) != a:
            return False
    return True


def _brute_force(first: str, second: str) -> bool:
    if len(first) != len(second):
        return False
    pairs = set(zip(first, second, strict=True))
    return len(pairs) == len(set(first)) == len(set(second))


if __name__ == "__main__":
    print(is_isomorphic("egg", "add"), is_isomorphic("ab", "aa"))
