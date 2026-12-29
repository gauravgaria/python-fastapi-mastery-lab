"""D12.L04: Aggregating subtree state in postorder

Level: Advanced   Estimated time: 25 minutes   Priority: C
Prerequisites: D12.L01
Concept note: dsa/concepts/d12_trees.md

Objective: decide what each subtree must report so that its parent can combine the answers.

Contract (empty tree is None):
- subtree_sizes: {node value: number of nodes in its subtree}; values are unique
- max_non_adjacent_sum: the largest sum of chosen node values where no chosen node is the
  parent of another chosen node; choosing nothing (0) is allowed
- diameter: number of edges on the longest path between any two nodes; 0 for an empty tree or
  a single node
Examples: for the tree 3 with children 2 and 3, grandchildren 3 (under 2) and 1 (under 3),
max_non_adjacent_sum -> 7
Edge cases: empty tree, negative values, a longest path that does not pass through the root.
Complexity target: O(n) time.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_l04_tree_dp.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_l04_tree_dp
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.L04 1
"""

from dsa.shared import TreeNode


def subtree_sizes(root: TreeNode | None) -> dict[int, int]:
    """Return the size of the subtree under every node."""
    # TODO: a helper returns a size and records it
    raise NotImplementedError("D12.L04 subtree_sizes: not implemented yet")


def max_non_adjacent_sum(root: TreeNode | None) -> int:
    """Return the best sum with no parent and child both chosen."""
    # TODO: return two values per subtree: with the root taken and with it skipped
    raise NotImplementedError("D12.L04 max_non_adjacent_sum: not implemented yet")


def diameter(root: TreeNode | None) -> int:
    """Return the number of edges on the longest path."""
    # TODO: return depths, but record left depth plus right depth at every node
    raise NotImplementedError("D12.L04 diameter: not implemented yet")


if __name__ == "__main__":
    tree = TreeNode(3, TreeNode(2, right=TreeNode(3)), TreeNode(3, right=TreeNode(1)))
    print(subtree_sizes(TreeNode(1, TreeNode(2))), max_non_adjacent_sum(tree), diameter(tree))
