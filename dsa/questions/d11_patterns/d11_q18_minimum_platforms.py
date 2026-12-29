"""D11.Q18: Fewest platforms for a timetable

Level: Intermediate   Estimated time: 25 minutes   Priority: B
Prerequisites: D11.Q17
Concept note: dsa/concepts/d11_greedy.md

Objective: track how many intervals are active at once.

Contract: train i occupies a platform during [arrivals[i], departures[i]): a platform freed at
time t can take a train arriving at t (the convention of D11.Q17). Return the number of
platforms needed. The two lists are not sorted. ValueError when lengths differ or an arrival is
not before its departure. Do not modify the inputs.
Examples: ([900, 940, 950], [910, 1200, 1120]) -> 2; ([1, 2], [2, 3]) -> 1
Edge cases: no trains, all at the same time, arrival equal to a departure.
Complexity target: O(n log n).

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q18_minimum_platforms.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q18_minimum_platforms
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q18 1
"""

from collections.abc import Sequence


def min_platforms(arrivals: Sequence[int], departures: Sequence[int]) -> int:
    """Return the peak number of trains present at once."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D11.Q18 min_platforms: not implemented yet")


if __name__ == "__main__":
    print(min_platforms([900, 940, 950], [910, 1200, 1120]))
