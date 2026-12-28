"""P01.05: Hashability, custom keys, collisions and complexity

Difficulty: Intermediate   Estimated time: 15 minutes
Concepts: __hash__, __eq__, dict keys, hash collisions, collection choice, Big-O

Level 1 (syntax):   is_hashable
Level 2 (concept):  ProductKey, CollidingKey
Level 3 (backend):  find_known_ids (must be linear; a test counts comparisons)

Rule to remember: objects that compare equal must have equal hashes.
Edge cases: a tuple containing a list, comparing with an unrelated type, keys that collide.

Run the tests:
    uv run pytest tests/labs/p01/test_p01_05_hashability.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p01_python_fundamentals.p01_05_hashability
"""


class ProductKey:
    """Dictionary key identifying a product in a region.

    Two keys are equal when `region` matches exactly and `sku` matches ignoring case.
    Comparing with any other type must defer to Python (return NotImplemented).

    Example:
        {ProductKey("eu", "ab-1"): 5}[ProductKey("eu", "AB-1")] -> 5
    """

    def __init__(self, region: str, sku: str) -> None:
        """Store `region` as given and `sku` upper-cased, as attributes of the same names."""
        # TODO: assign the two attributes
        raise NotImplementedError("P01.05 __init__: not implemented yet")

    def __eq__(self, other: object) -> bool:
        # TODO: check the type first, then compare the fields
        raise NotImplementedError("P01.05 __eq__: not implemented yet")

    def __hash__(self) -> int:
        # TODO: hash exactly the fields used by __eq__
        raise NotImplementedError("P01.05 __hash__: not implemented yet")


class CollidingKey:
    """A key whose hash always collides. Only `__eq__` can tell instances apart.

    `__hash__` is provided. Implement `__eq__` so distinct values remain distinct keys.
    """

    def __init__(self, value: str) -> None:
        self.value = value

    def __hash__(self) -> int:
        return 1

    def __eq__(self, other: object) -> bool:
        # TODO: return NotImplemented for other types, otherwise compare `value`
        raise NotImplementedError("P01.05 __eq__: not implemented yet")


def is_hashable(value: object) -> bool:
    """Return True if `value` can be used as a dict key or set member.

    Examples:
        is_hashable((1, 2))   -> True
        is_hashable((1, [2])) -> False
    """
    # TODO: the reliable way is to try hashing it
    raise NotImplementedError("P01.05 is_hashable: not implemented yet")


def find_known_ids(requested: list[str], catalogue: list[str]) -> list[str]:
    """Return the requested ids that exist in the catalogue, in requested order.

    Duplicates in `requested` are kept. Must run in O(len(requested) + len(catalogue)).

    Example:
        find_known_ids(["c", "x", "a"], ["a", "b", "c"]) -> ["c", "a"]
    """
    # TODO: choose a structure with constant-time membership and build it only once
    raise NotImplementedError("P01.05 find_known_ids: not implemented yet")


if __name__ == "__main__":
    print({ProductKey("eu", "ab-1"): 5}[ProductKey("eu", "AB-1")])
