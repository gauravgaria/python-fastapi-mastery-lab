"""D13.Q09: Evaluate ratios from known equations

Level: Advanced   Estimated time: 25 minutes   Priority: C
Prerequisites: D13.L02
Concept note: dsa/concepts/d13_graphs.md

Objective: multiply weights along a path in a graph of variables.

Contract: equations[i] = (a, b) with values[i] means a / b = values[i] > 0. For each query
(c, d) return c / d, or None when c or d is unknown or they are not connected. A known variable
divided by itself is 1.0; an unknown one is None. Equations are assumed consistent. ValueError
if the lists differ in length or a value is not positive.
Examples: a/b=2, b/c=3: query (a, c) -> 6.0; (c, a) -> 1/6
Edge cases: unknown variable, separate groups, self query, no equations.
Complexity target: O(V + E) per query.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q09_evaluate_ratios.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_q09_evaluate_ratios
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.Q09 1
"""

from collections import defaultdict
from collections.abc import Sequence


def evaluate_ratios(
    equations: Sequence[tuple[str, str]],
    values: Sequence[float],
    queries: Sequence[tuple[str, str]],
) -> list[float | None]:
    """Return the value of every queried ratio, or None."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D13.Q09 evaluate_ratios: not implemented yet")


if __name__ == "__main__":
    print(evaluate_ratios([("a", "b"), ("b", "c")], [2.0, 3.0], [("a", "c"), ("c", "a")]))
