"""D12.Q02: Count the nodes of a binary tree

Level: Beginner   Estimated time: 10 minutes   Priority: B
Prerequisites: D12.L01
Concept note: dsa/concepts/d12_trees.md

Objective: practise the basic "solve both children, add myself" recursion.

Contract: return the number of nodes; an empty tree has 0. The tree has no special shape.
Examples: [1, 2, 3, 4] -> 4; [] -> 0
Edge cases: empty tree, one node, missing children.
Complexity target: O(n) time.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q02_count_nodes.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_q02_count_nodes
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.Q02 1
"""

from dsa.shared import TreeNode


def count_nodes(root: TreeNode | None) -> int:
    """Return the number of nodes."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D12.Q02 count_nodes: not implemented yet")


if __name__ == "__main__":
    print(count_nodes(TreeNode(1, TreeNode(2), TreeNode(3))))
