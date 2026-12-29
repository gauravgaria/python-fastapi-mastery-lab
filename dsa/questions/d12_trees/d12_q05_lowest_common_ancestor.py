"""D12.Q05: Lowest common ancestor in a binary search tree

Level: Intermediate   Estimated time: 15 minutes   Priority: B
Prerequisites: D12.L02
Concept note: dsa/concepts/d12_trees.md

Objective: use the ordering to walk straight to the split point.

Contract: `root` is a valid binary search tree and both values exist in it. Return the deepest
node that has both as descendants; a node counts as its own descendant.
Examples: in [6, 2, 8, 0, 4, 7, 9]: (2, 8) -> node 6; (2, 4) -> node 2
Edge cases: one value is the ancestor of the other, equal values, arguments in either order.
Complexity target: O(h) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q05_lowest_common_ancestor.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_q05_lowest_common_ancestor
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.Q05 1
"""

from dsa.shared import TreeNode


def lowest_common_ancestor(root: TreeNode, first: int, second: int) -> TreeNode:
    """Return the node where the paths to the two values split."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D12.Q05 lowest_common_ancestor: not implemented yet")


if __name__ == "__main__":
    tree = TreeNode(6, TreeNode(2), TreeNode(8))
    print(lowest_common_ancestor(tree, 2, 8).value)
