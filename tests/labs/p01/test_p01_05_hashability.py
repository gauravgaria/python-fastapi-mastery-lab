import pytest


class CountingStr(str):
    """A str that counts equality checks, to detect quadratic lookups without timing."""

    comparisons = 0
    __hash__ = str.__hash__

    def __eq__(self, other: object) -> bool:
        CountingStr.comparisons += 1
        return str.__eq__(self, other)


def test_product_key_equality_and_hash(impl):
    first, second = impl.ProductKey("eu", "ab-1"), impl.ProductKey("eu", "AB-1")
    assert first.sku == "AB-1"
    assert first == second
    assert hash(first) == hash(second)
    assert {first: 5}[second] == 5
    assert first != impl.ProductKey("us", "ab-1")


def test_product_key_defers_for_other_types(impl):
    assert impl.ProductKey("eu", "a").__eq__("eu:a") is NotImplemented


def test_colliding_keys_stay_distinct(impl):
    table = {impl.CollidingKey("a"): 1, impl.CollidingKey("b"): 2}
    assert len(table) == 2
    assert table[impl.CollidingKey("b")] == 2
    assert impl.CollidingKey("a").__eq__("a") is NotImplemented


@pytest.mark.parametrize(
    ("value", "expected"),
    [(1, True), ((1, 2), True), (frozenset(), True), ([], False), ((1, [2]), False), ({}, False)],
)
def test_is_hashable(impl, value, expected):
    assert impl.is_hashable(value) is expected


def test_find_known_ids_keeps_order_and_duplicates(impl):
    assert impl.find_known_ids(["c", "x", "a", "c"], ["a", "b", "c"]) == ["c", "a", "c"]
    assert impl.find_known_ids([], ["a"]) == []


def test_find_known_ids_is_linear(impl):
    catalogue = [CountingStr(f"id-{n}") for n in range(300)]
    requested = [CountingStr(f"id-{n}") for n in range(300)]
    CountingStr.comparisons = 0
    assert len(impl.find_known_ids(requested, catalogue)) == 300
    assert CountingStr.comparisons < 1_000
