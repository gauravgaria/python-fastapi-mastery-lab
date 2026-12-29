"""P01.04: Lists, tuples, dicts, sets and frozensets (reference solution)

Concept: list (ordered, mutable), tuple (ordered, immutable, hashable if its items are),
dict (hash map that preserves insertion order), set / frozenset (unique hashable members,
mutable / immutable).

Java/Spring comparison: list ~ ArrayList, dict ~ LinkedHashMap, set ~ HashSet,
frozenset ~ Set.of(...). `dict.setdefault` or `collections.defaultdict` replaces
`computeIfAbsent`; sorting with a key function replaces a `Comparator` chain.

Common mistakes: `{}` is an empty dict, not a set; `list.sort()` returns None; relying on set
iteration order.

Production note: membership tests on a set are O(1) on average, on a list O(n).

Complexity: group_orders O(n); top_customers O(n + k log k) for k customers; set operations are
linear in the sizes involved.

Run the tests:
    uv run pytest tests/labs/p01/test_p01_04_collections.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p01_python_fundamentals.p01_04_collections
"""


def first_and_last(items: list[int]) -> tuple[int, int]:
    """Return the first and last element as a tuple.

    Raises:
        ValueError: if `items` is empty.

    Examples:
        first_and_last([3, 1, 4]) -> (3, 4)
        first_and_last([7])       -> (7, 7)
    """
    if not items:
        raise ValueError("items must not be empty")
    return items[0], items[-1]


def unique_tags(posts: list[list[str]]) -> frozenset[str]:
    """Return every distinct tag across all posts, lower-cased, as an immutable set.

    Example:
        unique_tags([["Python", "api"], ["python"]]) -> frozenset({"python", "api"})
    """
    return frozenset(tag.lower() for tags in posts for tag in tags)


def compare_permissions(granted: set[str], required: set[str]) -> dict[str, set[str]]:
    """Compare two permission sets.

    Returns:
        {"matched": in both, "missing": required but not granted,
         "extra": granted but not required}
    """
    return {
        "matched": granted & required,
        "missing": required - granted,
        "extra": granted - required,
    }


def group_orders(orders: list[tuple[str, float]]) -> dict[str, list[float]]:
    """Group `(customer, amount)` pairs by customer.

    Keys appear in order of first appearance; amounts keep their original order.

    Example:
        group_orders([("bo", 5.0), ("al", 1.0), ("bo", 2.0)]) -> {"bo": [5.0, 2.0], "al": [1.0]}
    """
    grouped: dict[str, list[float]] = {}
    for customer, amount in orders:
        grouped.setdefault(customer, []).append(amount)
    return grouped


def top_customers(orders: list[tuple[str, float]], limit: int) -> list[tuple[str, float]]:
    """Return up to `limit` `(customer, total)` pairs.

    Sorted by total, highest first; ties are ordered by customer name. A limit of 0 or less
    returns an empty list.
    """
    totals = {name: sum(amounts) for name, amounts in group_orders(orders).items()}
    # A tuple key sorts by several criteria; negating the number reverses only that criterion.
    ranked = sorted(totals.items(), key=lambda item: (-item[1], item[0]))
    return ranked[: max(limit, 0)]


if __name__ == "__main__":
    print(top_customers([("bo", 5.0), ("al", 9.0), ("bo", 2.0)], 2))
