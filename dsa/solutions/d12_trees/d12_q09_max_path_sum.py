"""D12.Q09: Maximum path sum in a binary tree (reference solution)

Design decision: the standard simple-path variant of an undirected tree.

At each node let left and right be the best **downward** sums of the children, clamped at 0
(a negative branch is left out).
- best path bending here = value + left + right  (candidate answer)
- returned to the parent = value + max(left, right)  (only one branch can continue upwards)

A downward-only problem would use just the second quantity.

Brute force: walk every simple path, O(n^2).
Complexity: O(n) time, O(h) stack.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q09_max_path_sum.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_q09_max_path_sum
"""

from dsa.shared import TreeNode


def max_path_sum(root: TreeNode | None) -> int:
    """Return the largest sum of any path."""
    if root is None:
        raise ValueError("an empty tree has no path")
    best = float("-inf")

    def downward(node: TreeNode | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left, right = max(downward(node.left), 0), max(downward(node.right), 0)
        best = max(best, node.value + left + right)
        return node.value + max(left, right)

    downward(root)
    return best


if __name__ == "__main__":
    print(max_path_sum(TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))))
