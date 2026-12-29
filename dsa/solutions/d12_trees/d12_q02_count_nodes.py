"""D12.Q02: Count the nodes of a binary tree (reference solution)

count(node) = 1 + count(left) + count(right), 0 for None.
For a *complete* tree there is an O(log^2 n) method using heights, which does not apply here.
Complexity: O(n) time, O(h) stack.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q02_count_nodes.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_q02_count_nodes
"""

from dsa.shared import TreeNode


def count_nodes(root: TreeNode | None) -> int:
    """Return the number of nodes."""
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)


if __name__ == "__main__":
    print(count_nodes(TreeNode(1, TreeNode(2), TreeNode(3))))
