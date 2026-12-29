"""D10.L02: dict, set, Counter and defaultdict in practice (reference solution)

dict and set operations are O(1) on average and O(n) in the worst case, when many keys collide.

- Counter and defaultdict remove the "if key not in d" boilerplate.
- `dict.setdefault` keeps the first value.
- Test membership with `in`, not with .get(): a cached None or 0 is still a hit.
- Hashability is recursive: a tuple is hashable only if all its items are.

Java comparison: merge/computeIfAbsent on HashMap play the same roles.
Use in practice: request deduplication by idempotency key (P08.03) and memoising embeddings by
content hash so that unchanged documents are not recomputed. A real cache also needs a size
limit and expiry (P08.06).

Run the tests:
    uv run pytest tests/dsa/d10/test_d10_l02_dict_and_set_operations.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d10_hashing.d10_l02_dict_and_set_operations
"""

from collections import Counter, defaultdict
from collections.abc import Callable, Hashable, Sequence


def count_words(words: Sequence[str]) -> dict[str, int]:
    """Return how often each word occurs."""
    return dict(Counter(words))


def group_by_length(words: Sequence[str]) -> dict[int, list[str]]:
    """Group words by their length."""
    groups: defaultdict[int, list[str]] = defaultdict(list)
    for word in words:
        groups[len(word)].append(word)
    return dict(groups)


def common_items(first: Sequence[int], second: Sequence[int]) -> list[int]:
    """Return distinct shared values in the order of `first`."""
    wanted = set(second)
    return [value for value in dict.fromkeys(first) if value in wanted]


def keep_first(records: Sequence[tuple[str, str]]) -> dict[str, str]:
    """Return a mapping in which the first value of each key wins."""
    result: dict[str, str] = {}
    for key, value in records:
        result.setdefault(key, value)
    return result


def is_hashable(value: object) -> bool:
    """Return True if `value` can be used as a dict key."""
    try:
        hash(value)
    except TypeError:
        return False
    return True


def cached[K: Hashable, V](cache: dict[K, V], key: K, compute: Callable[[K], V]) -> V:
    """Return the cached value, computing it only on a miss."""
    if key not in cache:
        cache[key] = compute(key)
    return cache[key]


if __name__ == "__main__":
    print(count_words(["a", "b", "a"]), group_by_length(["hi", "a", "me"]))
