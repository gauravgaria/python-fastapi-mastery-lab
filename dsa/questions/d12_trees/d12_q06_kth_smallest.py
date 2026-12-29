"""D12.Q06: Kth smallest value in a binary search tree

Level: Intermediate   Estimated time: 20 minutes   Priority: B
Prerequisites: D12.L02
Concept note: dsa/concepts/d12_trees.md

Objective: stop an inorder traversal as soon as the answer is known.

Contract: return the k-th smallest value of the valid search tree, counting from 1. ValueError
if k < 1 or k is larger than the number of nodes.
Examples: in [3, 1, 4, None, 2], k=1 -> 1 and k=3 -> 3
Edge cases: empty tree, k at both ends, k out of range, one-sided tree.
Complexity target: O(h + k) time, O(h) space.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q06_kth_smallest.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_q06_kth_smallest
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.Q06 1
"""

from dsa.shared import TreeNode


def kth_smallest(root: TreeNode | None, k: int) -> int:
    """Return the k-th smallest value (1-based)."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D12.Q06 kth_smallest: not implemented yet")


if __name__ == "__main__":
    print(kth_smallest(TreeNode(3, TreeNode(1, right=TreeNode(2)), TreeNode(4)), 3))
