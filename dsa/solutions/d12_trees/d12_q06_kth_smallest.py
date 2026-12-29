"""D12.Q06: Kth smallest value in a binary search tree (reference solution)

Inorder visits a search tree in ascending order, so the k-th visited node is the answer. The
iterative form can return immediately.

Brute force: collect the full inorder list and index it, O(n).
Complexity: O(h + k) time, O(h) space.
If the query is frequent, store subtree sizes in the nodes to descend in O(h).

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q06_kth_smallest.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_q06_kth_smallest
"""

from dsa.shared import TreeNode


def kth_smallest(root: TreeNode | None, k: int) -> int:
    """Return the k-th smallest value (1-based)."""
    stack: list[TreeNode] = []
    node, remaining = root, k
    while k >= 1 and (node is not None or stack):
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        remaining -= 1
        if remaining == 0:
            return node.value
        node = node.right
    raise ValueError(f"k={k} is out of range")


def _brute_force(root: TreeNode | None, k: int) -> int:
    def values(node: TreeNode | None) -> list[int]:
        return [] if node is None else [*values(node.left), node.value, *values(node.right)]

    return values(root)[k - 1]


if __name__ == "__main__":
    print(kth_smallest(TreeNode(3, TreeNode(1, right=TreeNode(2)), TreeNode(4)), 3))
