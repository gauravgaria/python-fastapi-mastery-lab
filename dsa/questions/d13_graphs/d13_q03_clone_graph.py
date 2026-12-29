"""D13.Q03: Deep copy a graph with cycles

Level: Intermediate   Estimated time: 15 minutes   Priority: B
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: copy every node exactly once and rebuild the links between the copies.

Contract: given a GraphNode (dsa.shared) of a connected graph, or None, return the matching
node of a completely new graph with the same values and neighbour order. No copied node or
neighbour list may be shared with the original, and the original stays unchanged. Do not use
the copy module.
Examples: two nodes pointing at each other become two new nodes pointing at each other
Edge cases: None, a self-loop, equal values on different nodes, cycles.
Complexity target: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q03_clone_graph.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q03_clone_graph
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q03 1
"""

from dsa.shared import GraphNode


def clone_graph(node: GraphNode | None) -> GraphNode | None:
    """Return a deep copy of the graph reachable from `node`."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q03 clone_graph: not implemented yet")


if __name__ == "__main__":
    first, second = GraphNode(1), GraphNode(2)
    first.neighbors.append(second)
    second.neighbors.append(first)
    print(clone_graph(first).neighbors[0].value)
