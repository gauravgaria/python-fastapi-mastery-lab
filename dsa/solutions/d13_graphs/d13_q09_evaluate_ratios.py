"""D13.Q09: Evaluate ratios from known equations (reference solution)

Model: variables are vertices; a / b = k gives edge a -> b with weight k and b -> a with 1/k.
c / d is the product of the weights along any path from c to d.

For many queries, a weighted union-find answers each in almost constant time.
Complexity: O(q (V + E)). Floating point results need approximate comparison.
Use in practice: unit or currency conversion through intermediate units.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_q09_evaluate_ratios.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_q09_evaluate_ratios
"""

from collections import defaultdict
from collections.abc import Sequence


def evaluate_ratios(
    equations: Sequence[tuple[str, str]],
    values: Sequence[float],
    queries: Sequence[tuple[str, str]],
) -> list[float | None]:
    """Return the value of every queried ratio, or None."""
    if len(equations) != len(values) or any(value <= 0 for value in values):
        raise ValueError("each equation needs one positive value")
    graph: defaultdict[str, dict[str, float]] = defaultdict(dict)
    for (top, bottom), value in zip(equations, values, strict=True):
        graph[top][bottom] = value
        graph[bottom][top] = 1 / value

    def ratio(start: str, goal: str) -> float | None:
        if start not in graph or goal not in graph:
            return None
        product = {start: 1.0}
        stack = [start]
        while stack:
            name = stack.pop()
            for other, factor in graph[name].items():
                if other not in product:
                    product[other] = product[name] * factor
                    stack.append(other)
        return product.get(goal)

    return [ratio(start, goal) for start, goal in queries]


if __name__ == "__main__":
    print(evaluate_ratios([("a", "b"), ("b", "c")], [2.0, 3.0], [("a", "c"), ("c", "a")]))
