"""D12.L02: Binary search tree insert, search and delete

Level: Intermediate   Estimated time: 60 minutes   Priority: A
Prerequisites: D12.L01
Concept note: dsa/concepts/d12_trees.md

Objective: keep the search-tree ordering through every operation, including all delete cases.

Contract for BinarySearchTree (`self.root` and `self._size` are already set up):
- insert(value): add it and return True; duplicates are rejected with False
- contains(value) -> bool
- delete(value): remove it and return True, or False when absent. Handle a leaf, one child and
  two children, including the root
- inorder(): the values in ascending order
- len(tree)
The invariant: everything in a left subtree is smaller than its node, everything in a right
subtree is larger.
Examples: insert 5, 3, 8 then inorder() -> [3, 5, 8]
Edge cases: empty tree, deleting the root, deleting a node with two children, missing value,
sorted insert order (which degenerates into a chain).
Complexity target: O(h) per operation for height h.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_l02_binary_search_tree.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_l02_binary_search_tree
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.L02 1
"""

from dsa.shared import TreeNode


class BinarySearchTree:
    """An unbalanced binary search tree without duplicates."""

    def __init__(self) -> None:
        """Create an empty tree."""
        self.root: TreeNode | None = None
        self._size = 0

    def __len__(self) -> int:
        """Return the number of values."""
        # TODO: a maintained counter
        raise NotImplementedError("D12.L02 BinarySearchTree.__len__: not implemented yet")

    def contains(self, value: int) -> bool:
        """Return True if `value` is stored."""
        # TODO: go left or right until found or None
        raise NotImplementedError("D12.L02 BinarySearchTree.contains: not implemented yet")

    def insert(self, value: int) -> bool:
        """Add `value`; return False for a duplicate."""
        # TODO: follow the search path to an empty child slot
        raise NotImplementedError("D12.L02 BinarySearchTree.insert: not implemented yet")

    def delete(self, value: int) -> bool:
        """Remove `value` and report whether it existed."""
        # TODO: a recursive helper that returns the new root of a subtree keeps the links simple
        raise NotImplementedError("D12.L02 BinarySearchTree.delete: not implemented yet")

    def inorder(self) -> list[int]:
        """Return the values in ascending order."""
        # TODO: left, node, right
        raise NotImplementedError("D12.L02 BinarySearchTree.inorder: not implemented yet")


if __name__ == "__main__":
    tree = BinarySearchTree()
    for number in (5, 3, 8, 7, 9):
        tree.insert(number)
    tree.delete(8)
    print(tree.inorder(), len(tree))
