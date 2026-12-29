"""D10.L02: dict, set, Counter and defaultdict in practice

Level: Beginner   Estimated time: 30 minutes   Priority: A
Prerequisites: P01.04, P01.05
Concept note: dsa/concepts/d10_hashing.md

Objective: use the built-in hash containers for counting, grouping, set logic and caching.
Hashability itself is covered in P01.05.

Contract:
- count_words: {word: occurrences}
- group_by_length: {length: words of that length, in input order}
- common_items: distinct values present in both, in order of first appearance in `first`
- keep_first: {key: value} where the first value seen for a key wins (deduplication)
- is_hashable: True if the value can be a dict key
- cached(cache, key, compute): return cache[key], calling compute(key) only when it is missing
Examples: count_words(["a", "b", "a"]) -> {"a": 2, "b": 1}; is_hashable(([],)) -> False
Edge cases: empty input, a cached value that is None or 0, a tuple containing a list.
Complexity target: O(n) average.

Run the tests:
    uv run pytest tests/dsa/d10/test_d10_l02_dict_and_set_operations.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d10_hashing.d10_l02_dict_and_set_operations
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D10.L02 1
"""

from collections import Counter, defaultdict
from collections.abc import Callable, Hashable, Sequence


def count_words(words: Sequence[str]) -> dict[str, int]:
    """Return how often each word occurs."""
    # TODO: Counter is a dict subclass
    raise NotImplementedError("D10.L02 count_words: not implemented yet")


def group_by_length(words: Sequence[str]) -> dict[int, list[str]]:
    """Group words by their length."""
    # TODO: defaultdict(list)
    raise NotImplementedError("D10.L02 group_by_length: not implemented yet")


def common_items(first: Sequence[int], second: Sequence[int]) -> list[int]:
    """Return distinct shared values in the order of `first`."""
    # TODO: a set for membership and a way to deduplicate in order
    raise NotImplementedError("D10.L02 common_items: not implemented yet")


def keep_first(records: Sequence[tuple[str, str]]) -> dict[str, str]:
    """Return a mapping in which the first value of each key wins."""
    # TODO: one dict method inserts only when the key is new
    raise NotImplementedError("D10.L02 keep_first: not implemented yet")


def is_hashable(value: object) -> bool:
    """Return True if `value` can be used as a dict key."""
    # TODO: call hash and catch TypeError
    raise NotImplementedError("D10.L02 is_hashable: not implemented yet")


def cached[K: Hashable, V](cache: dict[K, V], key: K, compute: Callable[[K], V]) -> V:
    """Return the cached value, computing it only on a miss."""
    # TODO: check membership, not truthiness
    raise NotImplementedError("D10.L02 cached: not implemented yet")


if __name__ == "__main__":
    print(count_words(["a", "b", "a"]), group_by_length(["hi", "a", "me"]))
