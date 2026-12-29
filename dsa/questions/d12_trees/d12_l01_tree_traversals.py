"""D12.L01: Tree terminology and traversals

Level: Beginner   Estimated time: 45 minutes   Priority: A
Prerequisites: D09.L01, D06.L01
Concept note: dsa/concepts/d12_trees.md

Objective: visit a binary tree in the four standard orders and measure height, depth and degree.

Contract (an empty tree is None):
- preorder, inorder, postorder: values in that order, recursively
- inorder_iterative: the same order as inorder, with an explicit stack instead of recursion
- level_order: one list of values per level, left to right, using a deque
- height: edges on the longest path down to a leaf; a leaf is 0, an empty tree -1
- depth_of(root, value): edges from the root to the first node with that value in preorder,
  or -1 when absent
- degree: number of children of a node (0, 1 or 2)
Examples: for root 1 with children 2 and 3, where 2 has children 4 and 5:
preorder -> [1,2,4,5,3], inorder -> [4,2,5,1,3], level_order -> [[1],[2,3],[4,5]]
Edge cases: empty tree, one node, a one-sided chain, a chain deeper than the recursion limit
for inorder_iterative.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_l01_tree_traversals.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_l01_tree_traversals
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.L01 1
"""

from collections import deque

from dsa.shared import TreeNode


def preorder(root: TreeNode | None) -> list[int]:
    """Return node, left subtree, right subtree."""
    # TODO: the empty tree is the base case
    raise NotImplementedError("D12.L01 preorder: not implemented yet")


def inorder(root: TreeNode | None) -> list[int]:
    """Return left subtree, node, right subtree."""
    # TODO: same shape as preorder with the node in the middle
    raise NotImplementedError("D12.L01 inorder: not implemented yet")


def postorder(root: TreeNode | None) -> list[int]:
    """Return left subtree, right subtree, node."""
    # TODO: children before the node
    raise NotImplementedError("D12.L01 postorder: not implemented yet")


def inorder_iterative(root: TreeNode | None) -> list[int]:
    """Return the inorder values without recursion."""
    # TODO: push the left spine, pop one node, go right
    raise NotImplementedError("D12.L01 inorder_iterative: not implemented yet")


def level_order(root: TreeNode | None) -> list[list[int]]:
    """Return the values grouped by level."""
    # TODO: the queue length at the start of a round is the size of that level
    raise NotImplementedError("D12.L01 level_order: not implemented yet")


def height(root: TreeNode | None) -> int:
    """Return the height in edges; -1 for an empty tree."""
    # TODO: one more than the taller child
    raise NotImplementedError("D12.L01 height: not implemented yet")


def depth_of(root: TreeNode | None, value: int) -> int:
    """Return the depth in edges of `value`, or -1."""
    # TODO: pass the current depth down
    raise NotImplementedError("D12.L01 depth_of: not implemented yet")


def degree(node: TreeNode) -> int:
    """Return the number of children."""
    # TODO: count the children that are not None
    raise NotImplementedError("D12.L01 degree: not implemented yet")


if __name__ == "__main__":
    tree = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    print(preorder(tree), inorder(tree), level_order(tree))
