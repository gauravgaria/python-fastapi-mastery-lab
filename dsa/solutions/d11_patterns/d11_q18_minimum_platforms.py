"""D11.Q18: Fewest platforms for a timetable (reference solution)

Idea: sort arrivals and departures separately. Walk through the arrivals; first release every
platform whose departure is at or before this arrival, then occupy one. The peak is the answer.
Which train leaves does not matter, only how many have left.

The answer cannot be smaller than the peak overlap, and that many platforms always suffice.

Brute force: count the trains present at each arrival time, O(n^2).
Complexity: O(n log n) time, O(n) space.
Use in practice: sizing a worker or connection pool from observed request start and end times.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q18_minimum_platforms.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d11_patterns.d11_q18_minimum_platforms
"""

from collections.abc import Sequence


def min_platforms(arrivals: Sequence[int], departures: Sequence[int]) -> int:
    """Return the peak number of trains present at once."""
    if len(arrivals) != len(departures):
        raise ValueError("arrivals and departures must have the same length")
    if any(a >= d for a, d in zip(arrivals, departures, strict=True)):
        raise ValueError("every arrival must be before its departure")
    leaving = sorted(departures)
    gone = peak = 0
    for arrived, time in enumerate(sorted(arrivals), start=1):
        while leaving[gone] <= time:
            gone += 1
        peak = max(peak, arrived - gone)
    return peak


def _brute_force(arrivals: Sequence[int], departures: Sequence[int]) -> int:
    trains = list(zip(arrivals, departures, strict=True))
    return max((sum(a <= time < d for a, d in trains) for time in arrivals), default=0)


if __name__ == "__main__":
    print(min_platforms([900, 940, 950], [910, 1200, 1120]))
