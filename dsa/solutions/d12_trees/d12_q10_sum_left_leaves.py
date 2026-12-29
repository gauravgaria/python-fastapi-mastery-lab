"""D12.Q10: Sum of the left leaves (reference solution)

A leaf cannot tell by itself which side it is on, so the traversal passes `is_left` down.
Complexity: O(n) time, O(h) stack.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q10_sum_left_leaves.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_q10_sum_left_leaves
"""

from dsa.shared import TreeNode


def sum_left_leaves(root: TreeNode | None) -> int:
    """Return the sum of all left leaf values."""

    def visit(node: TreeNode | None, is_left: bool) -> int:
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return node.value if is_left else 0
        return visit(node.left, True) + visit(node.right, False)

    return visit(root, False)


if __name__ == "__main__":
    print(sum_left_leaves(TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))))
