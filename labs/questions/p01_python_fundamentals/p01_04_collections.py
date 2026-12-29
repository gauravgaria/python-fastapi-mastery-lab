"""P01.04: Lists, tuples, dicts, sets and frozensets

Difficulty: Beginner   Estimated time: 15 minutes
Concepts: list, tuple, dict, set, frozenset, set algebra, sorting, grouping

Level 1 (syntax):   first_and_last
Level 2 (concept):  unique_tags, compare_permissions
Level 3 (backend):  group_orders, top_customers

Edge cases: empty input, a single element, duplicate values, and ties in the ranking.

Run the tests:
    uv run pytest tests/labs/p01/test_p01_04_collections.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p01_python_fundamentals.p01_04_collections
"""


def first_and_last(items: list[int]) -> tuple[int, int]:
    """Return the first and last element as a tuple.

    Raises:
        ValueError: if `items` is empty.

    Examples:
        first_and_last([3, 1, 4]) -> (3, 4)
        first_and_last([7])       -> (7, 7)
    """
    # TODO: use positive and negative indexes
    raise NotImplementedError("P01.04 first_and_last: not implemented yet")


def unique_tags(posts: list[list[str]]) -> frozenset[str]:
    """Return every distinct tag across all posts, lower-cased, as an immutable set.

    Example:
        unique_tags([["Python", "api"], ["python"]]) -> frozenset({"python", "api"})
    """
    # TODO: a nested comprehension can feed frozenset directly
    raise NotImplementedError("P01.04 unique_tags: not implemented yet")


def compare_permissions(granted: set[str], required: set[str]) -> dict[str, set[str]]:
    """Compare two permission sets.

    Returns:
        {"matched": in both, "missing": required but not granted,
         "extra": granted but not required}
    """
    # TODO: use set operators
    raise NotImplementedError("P01.04 compare_permissions: not implemented yet")


def group_orders(orders: list[tuple[str, float]]) -> dict[str, list[float]]:
    """Group `(customer, amount)` pairs by customer.

    Keys appear in order of first appearance; amounts keep their original order.

    Example:
        group_orders([("bo", 5.0), ("al", 1.0), ("bo", 2.0)]) -> {"bo": [5.0, 2.0], "al": [1.0]}
    """
    # TODO: unpack each tuple while looping
    raise NotImplementedError("P01.04 group_orders: not implemented yet")


def top_customers(orders: list[tuple[str, float]], limit: int) -> list[tuple[str, float]]:
    """Return up to `limit` `(customer, total)` pairs.

    Sorted by total, highest first; ties are ordered by customer name. A limit of 0 or less
    returns an empty list.
    """
    # TODO: total per customer, sort with a key function, slice
    raise NotImplementedError("P01.04 top_customers: not implemented yet")


if __name__ == "__main__":
    print(top_customers([("bo", 5.0), ("al", 9.0), ("bo", 2.0)], 2))
