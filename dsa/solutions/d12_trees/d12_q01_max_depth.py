"""D12.Q01: Maximum depth of a binary tree (reference solution)

Recursion: depth(node) = 1 + max(depth(left), depth(right)), with 0 for None.
Alternative: count the rounds of a level-order traversal.

Complexity: O(n) time, O(h) stack. A chain longer than the recursion limit needs the iterative
version.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q01_max_depth.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_q01_max_depth
"""

from dsa.shared import TreeNode


def max_depth(root: TreeNode | None) -> int:
    """Return the longest root-to-leaf path length in nodes."""
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


if __name__ == "__main__":
    print(max_depth(TreeNode(1, TreeNode(2))))
