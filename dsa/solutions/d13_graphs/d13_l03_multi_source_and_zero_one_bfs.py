"""D13.L03: Multi-source BFS and 0-1 BFS (reference solution)

Multi-source: put all sources in the queue at distance 0. It behaves like one BFS from an
imaginary vertex connected to all of them, and is far cheaper than one BFS per source.

0-1 BFS: the deque holds at most two consecutive distance values, d and d + 1. A 0-edge goes to
the **front** (still d), a 1-edge to the **back** (d + 1), so vertices leave in cost order.
A vertex may improve after first being queued, so compare distances instead of using a visited
set.

Ordinary BFS counts edges and is wrong for arbitrary weights; use Dijkstra (D13.L04) there.
Complexity: O(V + E) time, O(V + E) space.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l03_multi_source_and_zero_one_bfs.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_l03_multi_source_and_zero_one_bfs
"""

from collections import deque
from collections.abc import Iterable

from dsa.shared import Adjacency, WeightedAdjacency


def multi_source_distances(graph: Adjacency, sources: Iterable[int]) -> dict[int, int]:
    """Return the distance from each reachable vertex to its nearest source."""
    distance: dict[int, int] = {}
    for source in sources:
        if source not in graph:
            raise KeyError(source)
        distance[source] = 0
    queue = deque(distance)
    while queue:
        vertex = queue.popleft()
        for neighbour in graph[vertex]:
            if neighbour not in distance:
                distance[neighbour] = distance[vertex] + 1
                queue.append(neighbour)
    return distance


def zero_one_bfs(graph: WeightedAdjacency, start: int) -> dict[int, int]:
    """Return cheapest costs when every weight is 0 or 1."""
    if start not in graph:
        raise KeyError(start)
    if any(weight not in (0, 1) for edges in graph.values() for _, weight in edges):
        raise ValueError("0-1 BFS needs weights of 0 or 1")
    distance = {start: 0}
    queue = deque([start])
    while queue:
        vertex = queue.popleft()
        for neighbour, weight in graph[vertex]:
            candidate = distance[vertex] + weight
            if neighbour not in distance or candidate < distance[neighbour]:
                distance[neighbour] = candidate
                if weight:
                    queue.append(neighbour)
                else:
                    queue.appendleft(neighbour)
    return distance


if __name__ == "__main__":
    line = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2, 4], 4: [3]}
    print(multi_source_distances(line, [0, 4]))
