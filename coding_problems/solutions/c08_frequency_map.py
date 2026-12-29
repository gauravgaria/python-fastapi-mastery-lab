"""C08: Frequency map (reference solution)

Approach: collections.Counter does the counting; convert to a plain dict.

Alternatives: counts[item] = counts.get(item, 0) + 1, or defaultdict(int). Know the manual
form for interviews.

Complexity: O(n) time, O(k) space for k distinct items.
Java comparison: Collectors.groupingBy(identity(), LinkedHashMap::new, counting()).

Run the tests:
    uv run pytest tests/coding_problems/test_c08_frequency_map.py --target=solutions -v
Run this file:
    uv run python -m coding_problems.solutions.c08_frequency_map
"""

from collections import Counter
from collections.abc import Iterable


def frequency_map[T](items: Iterable[T]) -> dict[T, int]:
    """Return item -> number of occurrences."""
    return dict(Counter(items))


if __name__ == "__main__":
    print(frequency_map("mississippi"))
