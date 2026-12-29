"""D12.Q08: Height of an N-ary tree (reference solution)

height(node) = 1 + the maximum child height, where "no child" counts as -1, so a leaf is 0.
`max(..., default=-1)` expresses that directly.
Complexity: O(n) time, O(h) stack.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q08_nary_height.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_q08_nary_height
"""

from dsa.shared import NaryNode


def nary_height(root: NaryNode | None) -> int:
    """Return the number of edges on the longest downward path."""
    if root is None:
        return -1
    return 1 + max((nary_height(child) for child in root.children), default=-1)


if __name__ == "__main__":
    print(nary_height(NaryNode(1, [NaryNode(2, [NaryNode(3)])])))
