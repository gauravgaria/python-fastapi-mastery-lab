"""D12.Q03: Sum of all values in a binary tree

Level: Beginner   Estimated time: 10 minutes   Priority: B
Prerequisites: D12.L01
Concept note: dsa/concepts/d12_trees.md

Objective: aggregate values during a traversal.

Contract: return the sum of all node values; an empty tree sums to 0.
Examples: [1, 2, 3] -> 6; [] -> 0
Edge cases: empty tree, negative values, values that cancel out.
Complexity target: O(n) time.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q03_sum_values.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_q03_sum_values
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.Q03 1
"""

from dsa.shared import TreeNode


def sum_values(root: TreeNode | None) -> int:
    """Return the sum of all node values."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D12.Q03 sum_values: not implemented yet")


if __name__ == "__main__":
    print(sum_values(TreeNode(1, TreeNode(2), TreeNode(3))))
