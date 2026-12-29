"""D12.L01: Tree terminology and traversals (reference solution)

A node's **depth** counts edges from the root; its **height** counts edges down to its deepest
leaf; its **degree** is its number of children.

Recursive traversals differ only in when the node itself is recorded: before (pre), between
(in) or after (post) the two subtrees. The iterative inorder pushes the whole left spine, pops
a node, then turns to its right child.

Complexity: O(n) time. Recursion uses O(h) stack for height h, which is n for a chain; the
explicit stack uses O(h) heap and is not limited by the recursion limit. Level order uses O(w)
queue space for the widest level.

Java comparison: identical, with ArrayDeque as the queue.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_l01_tree_traversals.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_l01_tree_traversals
"""

from collections import deque

from dsa.shared import TreeNode


def preorder(root: TreeNode | None) -> list[int]:
    """Return node, left subtree, right subtree."""
    if root is None:
        return []
    return [root.value, *preorder(root.left), *preorder(root.right)]


def inorder(root: TreeNode | None) -> list[int]:
    """Return left subtree, node, right subtree."""
    if root is None:
        return []
    return [*inorder(root.left), root.value, *inorder(root.right)]


def postorder(root: TreeNode | None) -> list[int]:
    """Return left subtree, right subtree, node."""
    if root is None:
        return []
    return [*postorder(root.left), *postorder(root.right), root.value]


def inorder_iterative(root: TreeNode | None) -> list[int]:
    """Return the inorder values without recursion."""
    values: list[int] = []
    stack: list[TreeNode] = []
    node = root
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        values.append(node.value)
        node = node.right
    return values


def level_order(root: TreeNode | None) -> list[list[int]]:
    """Return the values grouped by level."""
    levels: list[list[int]] = []
    queue = deque([root] if root is not None else [])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            queue.extend(child for child in (node.left, node.right) if child is not None)
        levels.append(level)
    return levels


def height(root: TreeNode | None) -> int:
    """Return the height in edges; -1 for an empty tree."""
    if root is None:
        return -1
    return 1 + max(height(root.left), height(root.right))


def depth_of(root: TreeNode | None, value: int) -> int:
    """Return the depth in edges of `value`, or -1."""
    stack = [(root, 0)]
    while stack:
        node, depth = stack.pop()
        if node is None:
            continue
        if node.value == value:
            return depth
        stack.append((node.right, depth + 1))
        stack.append((node.left, depth + 1))
    return -1


def degree(node: TreeNode) -> int:
    """Return the number of children."""
    return (node.left is not None) + (node.right is not None)


if __name__ == "__main__":
    tree = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    print(preorder(tree), inorder(tree), level_order(tree))
