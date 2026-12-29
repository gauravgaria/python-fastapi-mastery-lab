"""D12.Q05: Lowest common ancestor in a binary search tree (reference solution)

Idea: if both values are smaller than the node go left, if both are larger go right;
otherwise the paths split here (or one of them is here), so this is the answer.

For a general binary tree, without ordering, a postorder search costs O(n).
Complexity: O(h) time, O(1) space.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q05_lowest_common_ancestor.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_q05_lowest_common_ancestor
"""

from dsa.shared import TreeNode


def lowest_common_ancestor(root: TreeNode, first: int, second: int) -> TreeNode:
    """Return the node where the paths to the two values split."""
    node = root
    while True:
        if first < node.value and second < node.value:
            node = node.left
        elif first > node.value and second > node.value:
            node = node.right
        else:
            return node


if __name__ == "__main__":
    tree = TreeNode(6, TreeNode(2), TreeNode(8))
    print(lowest_common_ancestor(tree, 2, 8).value)
