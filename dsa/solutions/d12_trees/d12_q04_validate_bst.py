"""D12.Q04: Is this a binary search tree? (reference solution)

Invariant: each node must lie inside an open interval (low, high) set by its ancestors. Going
left tightens `high`, going right tightens `low`.

Comparing only parent and child is the classic mistake. Alternative: an inorder traversal must
be strictly increasing.

Complexity: O(n) time, O(h) stack.
Java comparison: use Long or null bounds, because Integer.MIN_VALUE can be a real value;
Python's None (or float infinity) avoids that.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q04_validate_bst.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_q04_validate_bst
"""

from dsa.shared import TreeNode


def is_valid_bst(root: TreeNode | None) -> bool:
    """Return True if the tree satisfies the search-tree ordering."""

    def check(node: TreeNode | None, low: float, high: float) -> bool:
        if node is None:
            return True
        if not low < node.value < high:
            return False
        return check(node.left, low, node.value) and check(node.right, node.value, high)

    return check(root, float("-inf"), float("inf"))


if __name__ == "__main__":
    print(is_valid_bst(TreeNode(2, TreeNode(1), TreeNode(3))))
