"""D13.L03: Multi-source BFS and 0-1 BFS

Level: Intermediate   Estimated time: 40 minutes   Priority: B
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: extend BFS to many starting points and to edge weights that are only 0 or 1.

Contract:
- multi_source_distances: fewest edges from the nearest source; reachable vertices only; no
  sources gives {}; an unknown source raises KeyError
- zero_one_bfs: cheapest cost from start over a weighted adjacency list, reachable vertices
  only. Every weight in the graph must be 0 or 1, otherwise ValueError. Unknown start raises
  KeyError. Use a deque, not a priority queue
Examples: path 0-1-2-3-4 with sources [0, 4] -> {0:0, 4:0, 1:1, 3:1, 2:2}
Edge cases: duplicate sources, unreachable vertices, a zero-weight cycle, invalid weight in an
unreachable part.
Complexity target: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l03_multi_source_and_zero_one_bfs.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_l03_multi_source_and_zero_one_bfs
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.L03 1
"""

from collections import deque
from collections.abc import Iterable

from dsa.shared import Adjacency, WeightedAdjacency


def multi_source_distances(graph: Adjacency, sources: Iterable[int]) -> dict[int, int]:
    """Return the distance from each reachable vertex to its nearest source."""
    # TODO: seed the queue with every source before the loop
    raise NotImplementedError("D13.L03 multi_source_distances: not implemented yet")


def zero_one_bfs(graph: WeightedAdjacency, start: int) -> dict[int, int]:
    """Return cheapest costs when every weight is 0 or 1."""
    # TODO: front of the deque for weight 0, back for weight 1
    raise NotImplementedError("D13.L03 zero_one_bfs: not implemented yet")


if __name__ == "__main__":
    line = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2, 4], 4: [3]}
    print(multi_source_distances(line, [0, 4]))
