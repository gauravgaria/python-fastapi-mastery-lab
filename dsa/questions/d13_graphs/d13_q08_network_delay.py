"""D13.Q08: Time for a signal to reach every vertex

Level: Intermediate   Estimated time: 15 minutes   Priority: B
Prerequisites: D13.L04
Concept note: dsa/concepts/d13_graphs.md

Objective: apply Dijkstra and interpret the distances.

Contract: a weighted directed adjacency list with non-negative travel times. A signal leaves
`source` at time 0 and travels along every edge. Return when the last vertex receives it, or
None if some vertex never does. Negative weight raises ValueError; unknown source KeyError.
Examples: {0: [(1, 2), (2, 7)], 1: [(2, 3)], 2: []} from 0 -> 5
Edge cases: single vertex, unreachable vertex, zero delays, parallel edges.
Complexity target: O((V + E) log V).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q08_network_delay.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q08_network_delay
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q08 1
"""

import heapq

from dsa.shared import WeightedAdjacency


def max_delay(graph: WeightedAdjacency, source: int) -> int | None:
    """Return the largest shortest-path time from `source`, or None."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q08 max_delay: not implemented yet")


if __name__ == "__main__":
    print(max_delay({0: [(1, 2), (2, 7)], 1: [(2, 3)], 2: []}, 0))
