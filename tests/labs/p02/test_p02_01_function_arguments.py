import pytest


def test_total_price(impl):
    assert impl.total_price(10, 5) == 15.0
    assert impl.total_price(10, 5, tax_rate=0.2) == 18.0
    assert impl.total_price() == 0.0


def test_build_query(impl):
    assert impl.build_query("/items", q="a b", page=2) == "/items?page=2&q=a+b"
    assert impl.build_query("/items", q=None) == "/items"
    assert impl.build_query("/items") == "/items"
    assert impl.build_query("/items", flag=0) == "/items?flag=0"


def test_sort_people(impl):
    people = [("bo", 30), ("al", 30), ("cy", 41)]
    assert impl.sort_people(people) == [("cy", 41), ("al", 30), ("bo", 30)]
    assert people == [("bo", 30), ("al", 30), ("cy", 41)]


def test_split_first(impl):
    assert impl.split_first([1, 2, 3]) == (1, [2, 3])
    assert impl.split_first([9]) == (9, [])
    with pytest.raises(ValueError):
        impl.split_first([])


def test_call_with_defaults(impl):
    overrides = {"b": 3}
    assert impl.call_with_defaults(dict, (), overrides, a=1, b=2) == {"a": 1, "b": 3}
    assert overrides == {"b": 3}
    assert impl.call_with_defaults(divmod, (7, 2), {}) == (3, 1)
