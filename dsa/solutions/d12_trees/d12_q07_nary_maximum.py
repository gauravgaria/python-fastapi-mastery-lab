"""D12.Q07: Largest value in an N-ary tree (reference solution)

max(node) = the larger of the node value and the maximum of each child. `max` over a generator
with the node value included handles leaves without a special case.
An explicit stack version avoids the recursion limit.
Complexity: O(n) time, O(h) stack.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q07_nary_maximum.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_q07_nary_maximum
"""

from dsa.shared import NaryNode


def nary_max(root: NaryNode | None) -> int:
    """Return the largest value in the tree."""
    if root is None:
        raise ValueError("maximum of an empty tree")
    return max([root.value, *(nary_max(child) for child in root.children)])


if __name__ == "__main__":
    print(nary_max(NaryNode(1, [NaryNode(9), NaryNode(3)])))
