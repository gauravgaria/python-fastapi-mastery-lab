"""D12.Q08: Height of an N-ary tree

Level: Beginner   Estimated time: 10 minutes   Priority: B
Prerequisites: D12.L03
Concept note: dsa/concepts/d12_trees.md

Objective: take the maximum over many children, including none.

Contract: return the height in **edges**, as in D12.L01: a single node is 0 and an empty tree
is -1.
Examples: root with a child that has a child -> 2
Edge cases: empty tree, leaf, very wide tree, one deep branch among shallow ones.
Complexity target: O(n) time.

Run the tests:
    uv run pytest tests/dsa/d12/test_d12_q08_nary_height.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d12_trees.d12_q08_nary_height
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D12.Q08 1
"""

from dsa.shared import NaryNode


def nary_height(root: NaryNode | None) -> int:
    """Return the number of edges on the longest downward path."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D12.Q08 nary_height: not implemented yet")


if __name__ == "__main__":
    print(nary_height(NaryNode(1, [NaryNode(2, [NaryNode(3)])])))
