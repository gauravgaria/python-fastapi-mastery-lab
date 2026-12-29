"""D12.Q10: Sum of the left leaves

Level: Beginner   Estimated time: 15 minutes   Priority: B
Prerequisites: D12.L01
Concept note: dsa/concepts/d12_trees.md

Objective: pass information about a node's position down the traversal.

Contract: return the sum of the values of all leaves that are the **left** child of their
parent. The root on its own is not a left leaf. An empty tree gives 0.
Examples: [3, 9, 20, None, None, 15, 7] -> 24
Edge cases: single node, a left child that is not a leaf, only right children.
Complexity target: O(n) time.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q10_sum_left_leaves.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_q10_sum_left_leaves
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.Q10 1
"""

from dsa.shared import TreeNode


def sum_left_leaves(root: TreeNode | None) -> int:
    """Return the sum of all left leaf values."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D12.Q10 sum_left_leaves: not implemented yet")


if __name__ == "__main__":
    print(sum_left_leaves(TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))))
