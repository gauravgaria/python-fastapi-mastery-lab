"""D12.L04: Aggregating subtree state in postorder (reference solution)

Tree DP: solve the children first (postorder), then combine.

- size = 1 + left size + right size.
- non-adjacent sum: each subtree returns two numbers, the best with its root taken and the best
  with it skipped. take = value + skip(left) + skip(right); skip = sum of max of each child.
- diameter: each subtree returns its depth in nodes; the longest path bending at a node has
  left depth + right depth edges. Track the maximum separately from the returned value.

The key invariant: what is **returned** to the parent (something it can extend) differs from
the **answer** recorded at the node.

Brute force: recompute the depth at every node, O(n^2).
Complexity: O(n) time, O(h) stack.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_l04_tree_dp.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_l04_tree_dp
"""

from dsa.shared import TreeNode


def subtree_sizes(root: TreeNode | None) -> dict[int, int]:
    """Return the size of the subtree under every node."""
    sizes: dict[int, int] = {}

    def measure(node: TreeNode | None) -> int:
        if node is None:
            return 0
        sizes[node.value] = 1 + measure(node.left) + measure(node.right)
        return sizes[node.value]

    measure(root)
    return sizes


def max_non_adjacent_sum(root: TreeNode | None) -> int:
    """Return the best sum with no parent and child both chosen."""

    def solve(node: TreeNode | None) -> tuple[int, int]:
        if node is None:
            return 0, 0
        left_take, left_skip = solve(node.left)
        right_take, right_skip = solve(node.right)
        take = node.value + left_skip + right_skip
        skip = max(left_take, left_skip) + max(right_take, right_skip)
        return take, skip

    return max(solve(root))


def diameter(root: TreeNode | None) -> int:
    """Return the number of edges on the longest path."""
    longest = 0

    def depth(node: TreeNode | None) -> int:
        nonlocal longest
        if node is None:
            return 0
        left, right = depth(node.left), depth(node.right)
        longest = max(longest, left + right)
        return 1 + max(left, right)

    depth(root)
    return longest


if __name__ == "__main__":
    tree = TreeNode(3, TreeNode(2, right=TreeNode(3)), TreeNode(3, right=TreeNode(1)))
    print(subtree_sizes(TreeNode(1, TreeNode(2))), max_non_adjacent_sum(tree), diameter(tree))
