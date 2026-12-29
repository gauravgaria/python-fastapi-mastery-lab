"""Neutral scaffolding shared by DSA questions, solutions and tests.

Node types, type aliases and fixture builders only: no exercise is solved here, so questions can
import this module without seeing an answer.
"""

from collections import deque
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field

# Adjacency list: every vertex is a key, including isolated ones.
type Adjacency = Mapping[int, Sequence[int]]
# Weighted adjacency list of (neighbour, weight) pairs.
type WeightedAdjacency = Mapping[int, Sequence[tuple[int, int]]]


class NegativeCycleError(ValueError):
    """Shortest paths are undefined because a cycle has negative total weight."""


# eq=False keeps identity comparison: two nodes with equal values are still different nodes.
@dataclass(eq=False)
class ListNode:
    """Singly linked list node."""

    value: int
    next: "ListNode | None" = field(default=None, repr=False)


@dataclass(eq=False)
class DListNode:
    """Doubly linked list node."""

    value: int
    prev: "DListNode | None" = field(default=None, repr=False)
    next: "DListNode | None" = field(default=None, repr=False)


@dataclass(eq=False)
class TreeNode:
    """Binary tree node."""

    value: int
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None


@dataclass(eq=False)
class NaryNode:
    """Tree node with any number of ordered children."""

    value: int
    children: list["NaryNode"] = field(default_factory=list)


@dataclass(eq=False)
class GraphNode:
    """Node of an object graph; neighbour links may form cycles."""

    value: int
    neighbors: list["GraphNode"] = field(default_factory=list, repr=False)


def build_linked_list(values: Sequence[int], *, cycle_at: int | None = None) -> ListNode | None:
    """Build a list; with `cycle_at`, the tail links back to the node at that index."""
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:], strict=False):
        node.next = following
    if cycle_at is not None:
        nodes[-1].next = nodes[cycle_at]
    return nodes[0] if nodes else None


def build_tree(level_order: Sequence[int | None]) -> TreeNode | None:
    """Build a binary tree from level order, where None marks a missing child."""
    if not level_order or level_order[0] is None:
        return None
    root = TreeNode(level_order[0])
    parents = deque([root])
    values = iter(level_order[1:])
    while parents:
        parent = parents.popleft()
        for side in ("left", "right"):
            if (value := next(values, None)) is not None:
                child = TreeNode(value)
                setattr(parent, side, child)
                parents.append(child)
    return root
