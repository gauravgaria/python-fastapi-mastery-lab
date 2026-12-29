"""D12.Q07: Largest value in an N-ary tree

Level: Beginner   Estimated time: 10 minutes   Priority: B
Prerequisites: D12.L03
Concept note: dsa/concepts/d12_trees.md

Objective: traverse any number of children while keeping a running maximum.

Contract: return the largest node value; an empty tree (None) raises ValueError.
Examples: root 1 with children 9 and 3 -> 9
Edge cases: empty tree, one node, all negative values, maximum in a deep leaf.
Complexity target: O(n) time.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q07_nary_maximum.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_q07_nary_maximum
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.Q07 1
"""

from dsa.shared import NaryNode


def nary_max(root: NaryNode | None) -> int:
    """Return the largest value in the tree."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D12.Q07 nary_max: not implemented yet")


if __name__ == "__main__":
    print(nary_max(NaryNode(1, [NaryNode(9), NaryNode(3)])))
