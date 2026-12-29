"""P01.05: Hashability, custom keys, collisions and complexity (reference solution)

Concept: a dict finds a key by hashing it to a slot, then confirms with `==`. Colliding keys
(same hash, unequal) are still stored correctly, but every collision costs extra comparisons,
so a constant hash degrades operations from O(1) to O(n). Defining `__eq__` without `__hash__`
makes instances unhashable.

Java/Spring comparison: the `equals()` / `hashCode()` contract, with the same pitfall of
mutating a field that takes part in the hash. A `@dataclass(frozen=True)` is the closest
equivalent of a Java record and generates both methods for you.

Common mistakes: returning False instead of NotImplemented for foreign types; hashing fields
that `__eq__` ignores; mutating a key after inserting it.

Production note: `x in some_list` inside a loop is a frequent source of accidental O(n*m).

Complexity: find_known_ids is O(n + m) time and O(m) space.

Run the tests:
    uv run pytest tests/labs/p01/test_p01_05_hashability.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p01_python_fundamentals.p01_05_hashability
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
        self.region = region
        self.sku = sku.upper()  # normalise once so __eq__ and __hash__ cannot disagree

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ProductKey):
            return NotImplemented
        return (self.region, self.sku) == (other.region, other.sku)

    def __hash__(self) -> int:
        return hash((self.region, self.sku))


class CollidingKey:
    """A key whose hash always collides. Only `__eq__` can tell instances apart.

    `__hash__` is provided. Implement `__eq__` so distinct values remain distinct keys.
    """

    def __init__(self, value: str) -> None:
        self.value = value

    def __hash__(self) -> int:
        return 1

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CollidingKey):
            return NotImplemented
        return self.value == other.value


def is_hashable(value: object) -> bool:
    """Return True if `value` can be used as a dict key or set member.

    Examples:
        is_hashable((1, 2))   -> True
        is_hashable((1, [2])) -> False
    """
    try:
        hash(value)
    except TypeError:
        return False
    return True


def find_known_ids(requested: list[str], catalogue: list[str]) -> list[str]:
    """Return the requested ids that exist in the catalogue, in requested order.

    Duplicates in `requested` are kept. Must run in O(len(requested) + len(catalogue)).

    Example:
        find_known_ids(["c", "x", "a"], ["a", "b", "c"]) -> ["c", "a"]
    """
    known = set(catalogue)
    return [item for item in requested if item in known]


if __name__ == "__main__":
    print({ProductKey("eu", "ab-1"): 5}[ProductKey("eu", "AB-1")])
