"""D13.Q05: Can all courses be completed?

Level: Intermediate   Estimated time: 10 minutes   Priority: A
Prerequisites: D13.L08
Concept note: dsa/concepts/d13_graphs.md

Objective: recognise a dependency problem as directed cycle detection.

Contract: courses are 0..course_count-1. Each (course, required) pair means `required` must be
finished before `course`. Return True if every course can be completed. ValueError for an
unknown course.
Examples: 2, [(1, 0)] -> True; 2, [(1, 0), (0, 1)] -> False
Edge cases: no courses, no prerequisites, a course requiring itself, repeated pairs.
Complexity target: O(V + E).

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q05_course_prerequisites.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q05_course_prerequisites
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q05 1
"""

from collections.abc import Sequence


def can_finish(course_count: int, prerequisites: Sequence[tuple[int, int]]) -> bool:
    """Return True if no course depends on itself through a cycle."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q05 can_finish: not implemented yet")


if __name__ == "__main__":
    print(can_finish(2, [(1, 0)]), can_finish(2, [(1, 0), (0, 1)]))
