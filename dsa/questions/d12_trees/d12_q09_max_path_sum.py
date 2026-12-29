"""D12.Q09: Maximum path sum in a binary tree

Level: Advanced   Estimated time: 30 minutes   Priority: C
Prerequisites: D12.L04
Concept note: dsa/concepts/d12_trees.md

Objective: separate what a subtree can offer its parent from the best path inside it.

Contract: a path is a non-empty sequence of distinct nodes joined by parent-child edges, taken
in any direction. It may go up from one child, through a parent, and down into the other, and
it need not include the root or a leaf. Return the largest sum over all paths. ValueError for
an empty tree. (A "downward only" variant exists; this exercise is not it.)
Examples: [1, 2, 3] -> 6; [-10, 9, 20, None, None, 15, 7] -> 42; [-3] -> -3
Edge cases: all negative values, a single node, a best path far from the root.
Complexity target: O(n) time.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q09_max_path_sum.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_q09_max_path_sum
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.Q09 1
"""

from dsa.shared import TreeNode


def max_path_sum(root: TreeNode | None) -> int:
    """Return the largest sum of any path."""
    # TODO: a helper returns the best downward sum and records the best bent path
    raise NotImplementedError("D12.Q09 max_path_sum: not implemented yet")


if __name__ == "__main__":
    print(max_path_sum(TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))))
