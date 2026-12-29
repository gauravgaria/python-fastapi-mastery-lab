"""D13.Q11: Cheapest journey with limited stops (reference solution)

Idea: Bellman-Ford limited to max_stops + 1 rounds. Round k must read only the costs of round
k - 1 (copy the table), or one round could chain several flights.

Plain Dijkstra settles each city once by cost and can discard a slightly dearer route that has
fewer flights and is the only one that may continue.

Complexity: O(k E) time, O(V) space.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q11_cheapest_fare_with_stops.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q11_cheapest_fare_with_stops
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
    cities = [source, destination, *(city for u, v, _ in flights for city in (u, v))]
    if any(not 0 <= city < vertex_count for city in cities):
        raise ValueError("unknown city")
    if max_stops < 0 or any(price < 0 for *_, price in flights):
        raise ValueError("max_stops and prices must not be negative")
    cost = [math.inf] * vertex_count
    cost[source] = 0
    for _ in range(min(max_stops + 1, vertex_count)):
        previous = cost.copy()
        for start, end, price in flights:
            cost[end] = min(cost[end], previous[start] + price)
    return None if cost[destination] == math.inf else cost[destination]


if __name__ == "__main__":
    routes = [(0, 1, 100), (1, 2, 100), (0, 2, 500)]
    print(cheapest_fare(3, routes, 0, 2, 1), cheapest_fare(3, routes, 0, 2, 0))
