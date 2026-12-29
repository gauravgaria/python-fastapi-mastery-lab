"""D12.L03: N-ary tree with depth-first and breadth-first traversal (reference solution)

The binary left and right become a list of children. DFS uses the call stack or an explicit
stack (push children reversed so that the leftmost is handled first); BFS uses a queue.

Complexity: O(n) time; O(h) space for DFS, O(w) for BFS.
Java comparison: a node with a List<Node> children field.
Use in practice: comment threads, document section trees, file systems.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_l03_nary_tree.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d12_trees.d12_l03_nary_tree
"""

from collections import deque

from dsa.shared import NaryNode


def add_child(parent: NaryNode, value: int) -> NaryNode:
    """Attach a new last child and return it."""
    child = NaryNode(value)
    parent.children.append(child)
    return child


def dfs_values(root: NaryNode | None) -> list[int]:
    """Return the values in depth-first preorder."""
    if root is None:
        return []
    values = [root.value]
    for child in root.children:
        values.extend(dfs_values(child))
    return values


def bfs_values(root: NaryNode | None) -> list[int]:
    """Return the values level by level."""
    values: list[int] = []
    queue = deque([root] if root is not None else [])
    while queue:
        node = queue.popleft()
        values.append(node.value)
        queue.extend(node.children)
    return values


def leaf_values(root: NaryNode | None) -> list[int]:
    """Return the values of the leaves, left to right."""
    if root is None:
        return []
    if not root.children:
        return [root.value]
    return [value for child in root.children for value in leaf_values(child)]


if __name__ == "__main__":
    top = NaryNode(1)
    add_child(add_child(top, 2), 5)
    add_child(top, 3)
    print(dfs_values(top), bfs_values(top), leaf_values(top))
