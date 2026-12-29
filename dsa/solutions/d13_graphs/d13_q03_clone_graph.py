"""D13.Q03: Deep copy a graph with cycles (reference solution)

Idea: keep a mapping from original node to its copy. It is both the visited set and the way to
wire neighbours. Create the copy **before** exploring its neighbours, so cycles terminate.

Key by the node object, not by value: values may repeat.
copy.deepcopy does this with the same memo idea but recurses, so long chains can overflow.
Complexity: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q03_clone_graph.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q03_clone_graph
"""

from dsa.shared import GraphNode


def clone_graph(node: GraphNode | None) -> GraphNode | None:
    """Return a deep copy of the graph reachable from `node`."""
    if node is None:
        return None
    copies = {node: GraphNode(node.value)}
    stack = [node]
    while stack:
        original = stack.pop()
        for neighbour in original.neighbors:
            if neighbour not in copies:
                copies[neighbour] = GraphNode(neighbour.value)
                stack.append(neighbour)
            copies[original].neighbors.append(copies[neighbour])
    return copies[node]


if __name__ == "__main__":
    first, second = GraphNode(1), GraphNode(2)
    first.neighbors.append(second)
    second.neighbors.append(first)
    print(clone_graph(first).neighbors[0].value)
