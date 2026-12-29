"""D12.Q04: Is this a binary search tree?

Level: Intermediate   Estimated time: 20 minutes   Priority: A
Prerequisites: D12.L02
Concept note: dsa/concepts/d12_trees.md

Objective: check the ordering against all ancestors, not only the parent.

Contract: return True when every node is strictly greater than everything in its left subtree
and strictly smaller than everything in its right subtree. Duplicates make it invalid. An
empty tree is valid.
Examples: [2, 1, 3] -> True; [5, 1, 4, None, None, 3, 6] -> False;
[5, 4, 6, None, None, 3, 7] -> False (3 is in the right subtree of 5)
Edge cases: empty tree, one node, duplicate values, violation deep in a subtree.
Complexity target: O(n) time.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q04_validate_bst.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_q04_validate_bst
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.Q04 1
"""

from dsa.shared import TreeNode


def is_valid_bst(root: TreeNode | None) -> bool:
    """Return True if the tree satisfies the search-tree ordering."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D12.Q04 is_valid_bst: not implemented yet")


if __name__ == "__main__":
    print(is_valid_bst(TreeNode(2, TreeNode(1), TreeNode(3))))
