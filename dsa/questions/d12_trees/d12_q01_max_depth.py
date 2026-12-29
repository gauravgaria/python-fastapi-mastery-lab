"""D12.Q01: Maximum depth of a binary tree

Level: Beginner   Estimated time: 10 minutes   Priority: A
Prerequisites: D12.L01
Concept note: dsa/concepts/d12_trees.md

Objective: combine the two child results at each node.

Contract: return the number of **nodes** on the longest path from the root to a leaf; an empty
tree is 0. (D12.L01 measures height in edges, which is one less.)
Examples: [3, 9, 20, None, None, 15, 7] in level order -> 3; [] -> 0
Edge cases: empty tree, one node, a one-sided chain.
Complexity target: O(n) time.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q01_max_depth.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_q01_max_depth
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.Q01 1
"""

from dsa.shared import TreeNode


def max_depth(root: TreeNode | None) -> int:
    """Return the longest root-to-leaf path length in nodes."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D12.Q01 max_depth: not implemented yet")


if __name__ == "__main__":
    print(max_depth(TreeNode(1, TreeNode(2))))
