"""D12.L02: Binary search tree insert, search and delete (reference solution)

Search and insert follow one path: left when smaller, right when larger.

Delete:
1. leaf: unlink it;
2. one child: replace the node by that child;
3. two children: copy the smallest value of the right subtree (the inorder successor) into the
   node, then delete that successor, which has no left child (case 1 or 2).

Complexity: O(h). h is about log n for random insert order but n for sorted input, because this
tree does not rebalance. Recursive delete and inorder use O(h) stack.
Java comparison: TreeMap is a red-black tree and stays balanced. Python has no built-in
equivalent; bisect on a sorted list is the usual substitute.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_l02_binary_search_tree.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_l02_binary_search_tree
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
        return self._size

    def contains(self, value: int) -> bool:
        """Return True if `value` is stored."""
        node = self.root
        while node is not None and node.value != value:
            node = node.left if value < node.value else node.right
        return node is not None

    def insert(self, value: int) -> bool:
        """Add `value`; return False for a duplicate."""
        if self.contains(value):
            return False
        self._size += 1
        if self.root is None:
            self.root = TreeNode(value)
            return True
        node = self.root
        while True:
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, TreeNode(value))
                return True
            node = child

    def delete(self, value: int) -> bool:
        """Remove `value` and report whether it existed."""
        if not self.contains(value):
            return False
        self.root = self._remove(self.root, value)
        self._size -= 1
        return True

    def inorder(self) -> list[int]:
        """Return the values in ascending order."""
        values: list[int] = []

        def visit(node: TreeNode | None) -> None:
            if node is not None:
                visit(node.left)
                values.append(node.value)
                visit(node.right)

        visit(self.root)
        return values

    def _remove(self, node: TreeNode, value: int) -> TreeNode | None:
        if value < node.value:
            node.left = self._remove(node.left, value)
        elif value > node.value:
            node.right = self._remove(node.right, value)
        elif node.left is None:
            return node.right
        elif node.right is None:
            return node.left
        else:
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.value = successor.value
            node.right = self._remove(node.right, successor.value)
        return node


if __name__ == "__main__":
    tree = BinarySearchTree()
    for number in (5, 3, 8, 7, 9):
        tree.insert(number)
    tree.delete(8)
    print(tree.inorder(), len(tree))
