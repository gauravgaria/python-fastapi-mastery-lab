"""D11.Q12: The k most frequent items

Level: Intermediate   Estimated time: 20 minutes   Priority: B
Prerequisites: D10.L02
Concept note: dsa/concepts/d11_hashing.md

Objective: combine counting with a partial selection and a deterministic tie rule.

Contract: return the k items that occur most often, most frequent first; equally frequent items
are ordered alphabetically. If k exceeds the number of distinct items return all of them.
k < 0 raises ValueError.
Examples: (["b", "a", "b", "c", "a", "b"], 2) -> ["b", "a"]; (["y", "x"], 1) -> ["x"]
Edge cases: k = 0, empty input, ties at the cut-off.
Complexity target: O(n + d log k) for d distinct items.

Run the tests:
    uv run pytest tests/dsa/d11/test_d11_q12_top_k_frequent.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d11_patterns.d11_q12_top_k_frequent
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D11.Q12 1
"""

import heapq
from collections import Counter
from collections.abc import Sequence


def top_k_frequent(items: Sequence[str], k: int) -> list[str]:
    """Return the `k` most frequent items with alphabetical tie breaking."""
    # TODO: your solution (stuck? see the hint command at the top of this file)
    raise NotImplementedError("D11.Q12 top_k_frequent: not implemented yet")


if __name__ == "__main__":
    print(top_k_frequent(["b", "a", "b", "c", "a", "b"], 2))
