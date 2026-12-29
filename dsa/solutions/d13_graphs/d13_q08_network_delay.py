"""D13.Q08: Time for a signal to reach every vertex (reference solution)

The arrival time at a vertex is its shortest distance, and the answer is the largest of those.
If Dijkstra does not reach every vertex, the answer is None.

Complexity: O((V + E) log V).
Use in practice: worst-case propagation time through services that forward in parallel.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q08_network_delay.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q08_network_delay
"""

import heapq

from dsa.shared import WeightedAdjacency


def max_delay(graph: WeightedAdjacency, source: int) -> int | None:
    """Return the largest shortest-path time from `source`, or None."""
    if source not in graph:
        raise KeyError(source)
    if any(weight < 0 for edges in graph.values() for _, weight in edges):
        raise ValueError("delays must not be negative")
    settled: dict[int, int] = {}
    heap = [(0, source)]
    while heap:
        time, vertex = heapq.heappop(heap)
        if vertex in settled:
            continue
        settled[vertex] = time
        for neighbour, delay in graph[vertex]:
            if neighbour not in settled:
                heapq.heappush(heap, (time + delay, neighbour))
    return max(settled.values()) if len(settled) == len(graph) else None


if __name__ == "__main__":
    print(max_delay({0: [(1, 2), (2, 7)], 1: [(2, 3)], 2: []}, 0))
