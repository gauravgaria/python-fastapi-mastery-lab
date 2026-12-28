import pytest


def test_first_and_last(impl):
    assert impl.first_and_last([3, 1, 4]) == (3, 4)
    assert impl.first_and_last([7]) == (7, 7)
    with pytest.raises(ValueError):
        impl.first_and_last([])


def test_unique_tags(impl):
    result = impl.unique_tags([["Python", "api"], ["python"], []])
    assert isinstance(result, frozenset)
    assert result == {"python", "api"}


def test_compare_permissions(impl):
    assert impl.compare_permissions({"read", "debug"}, {"read", "write"}) == {
        "matched": {"read"},
        "missing": {"write"},
        "extra": {"debug"},
    }


def test_group_orders_preserves_order(impl):
    result = impl.group_orders([("bo", 5.0), ("al", 1.0), ("bo", 2.0)])
    assert list(result) == ["bo", "al"]
    assert result == {"bo": [5.0, 2.0], "al": [1.0]}
    assert impl.group_orders([]) == {}


@pytest.mark.parametrize(
    ("limit", "expected"),
    [
        (2, [("cy", 9.0), ("al", 7.0)]),
        (10, [("cy", 9.0), ("al", 7.0), ("bo", 7.0)]),
        (0, []),
        (-1, []),
    ],
)
def test_top_customers(impl, limit, expected):
    orders = [("bo", 5.0), ("al", 7.0), ("cy", 9.0), ("bo", 2.0)]
    assert impl.top_customers(orders, limit) == expected
