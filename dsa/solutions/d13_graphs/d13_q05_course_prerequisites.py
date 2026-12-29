"""D13.Q05: Can all courses be completed? (reference solution)

All courses can be taken exactly when the dependency graph has no directed cycle. Kahn's
algorithm (D13.L08) counts how many courses become available; fewer than all means a cycle.

Alternative: DFS with three colours (unvisited, on the current path, finished).
Complexity: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q05_course_prerequisites.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q05_course_prerequisites
"""

from collections.abc import Sequence


def can_finish(course_count: int, prerequisites: Sequence[tuple[int, int]]) -> bool:
    """Return True if no course depends on itself through a cycle."""
    unlocks: list[list[int]] = [[] for _ in range(course_count)]
    missing = [0] * course_count
    for course, required in prerequisites:
        if not (0 <= course < course_count and 0 <= required < course_count):
            raise ValueError(f"unknown course in {(course, required)}")
        unlocks[required].append(course)
        missing[course] += 1
    ready = [course for course in range(course_count) if missing[course] == 0]
    for course in ready:
        for following in unlocks[course]:
            missing[following] -= 1
            if missing[following] == 0:
                ready.append(following)
    return len(ready) == course_count


if __name__ == "__main__":
    print(can_finish(2, [(1, 0)]), can_finish(2, [(1, 0), (0, 1)]))
