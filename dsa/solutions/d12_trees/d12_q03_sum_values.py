"""D12.Q03: Sum of all values in a binary tree (reference solution)

Any traversal works; the recursion adds the node value to the sums of both subtrees.
Complexity: O(n) time, O(h) stack.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q03_sum_values.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_q03_sum_values
"""

from dsa.shared import TreeNode


def sum_values(root: TreeNode | None) -> int:
    """Return the sum of all node values."""
    if root is None:
        return 0
    return root.value + sum_values(root.left) + sum_values(root.right)


if __name__ == "__main__":
    print(sum_values(TreeNode(1, TreeNode(2), TreeNode(3))))
