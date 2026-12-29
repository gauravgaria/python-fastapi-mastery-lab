"""D13.Q11: Cheapest journey with limited stops

Level: Advanced   Estimated time: 25 minutes   Priority: C
Prerequisites: D13.L04
Concept note: dsa/concepts/d13_graphs.md

Objective: respect a second limit that plain Dijkstra does not track.

Contract: cities 0..vertex_count-1, one-way flights (from, to, price) with price >= 0. Return
the cheapest price from source to destination using at most `max_stops` intermediate cities
(so at most max_stops + 1 flights), or None. source == destination costs 0. ValueError for an
unknown city, a negative price or max_stops < 0.
Examples: flights 0->1 100, 1->2 100, 0->2 500: stops 1 -> 200, stops 0 -> 500
Edge cases: unreachable destination, a cheaper route that uses too many flights, zero stops.
Complexity target: O(max_stops x flights).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q11_cheapest_fare_with_stops.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q11_cheapest_fare_with_stops
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q11 1
"""

import math
from collections.abc import Sequence


def cheapest_fare(
    vertex_count: int,
    flights: Sequence[tuple[int, int, int]],
    source: int,
    destination: int,
    max_stops: int,
) -> int | None:
    """Return the cheapest price within the stop limit, or None."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q11 cheapest_fare: not implemented yet")


if __name__ == "__main__":
    routes = [(0, 1, 100), (1, 2, 100), (0, 2, 500)]
    print(cheapest_fare(3, routes, 0, 2, 1), cheapest_fare(3, routes, 0, 2, 0))
