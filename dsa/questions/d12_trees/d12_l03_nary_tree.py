"""D12.L03: N-ary tree with depth-first and breadth-first traversal

Level: Beginner   Estimated time: 20 minutes   Priority: B
Prerequisites: D12.L01
Concept note: dsa/concepts/d12_trees.md

Objective: generalise traversals to any number of children.

Contract:
- add_child(parent, value): append a new node to parent.children and return it
- dfs_values: preorder (node first, then children left to right)
- bfs_values: level by level, left to right
- leaf_values: values of nodes without children, left to right
An empty tree is None and gives [].
Examples: root 1 with children 2, 3, 4, where 2 has child 5:
dfs -> [1,2,5,3,4], bfs -> [1,2,3,4,5], leaves -> [5,3,4]
Edge cases: empty tree, one node, one wide level.
Complexity target: O(n) time.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_l03_nary_tree.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_l03_nary_tree
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.L03 1
"""

from collections import deque

from dsa.shared import NaryNode


def add_child(parent: NaryNode, value: int) -> NaryNode:
    """Attach a new last child and return it."""
    # TODO: create, append, return
    raise NotImplementedError("D12.L03 add_child: not implemented yet")


def dfs_values(root: NaryNode | None) -> list[int]:
    """Return the values in depth-first preorder."""
    # TODO: the node first, then each child
    raise NotImplementedError("D12.L03 dfs_values: not implemented yet")


def bfs_values(root: NaryNode | None) -> list[int]:
    """Return the values level by level."""
    # TODO: a deque as the queue
    raise NotImplementedError("D12.L03 bfs_values: not implemented yet")


def leaf_values(root: NaryNode | None) -> list[int]:
    """Return the values of the leaves, left to right."""
    # TODO: a leaf has no children
    raise NotImplementedError("D12.L03 leaf_values: not implemented yet")


if __name__ == "__main__":
    top = NaryNode(1)
    add_child(add_child(top, 2), 5)
    add_child(top, 3)
    print(dfs_values(top), bfs_values(top), leaf_values(top))
