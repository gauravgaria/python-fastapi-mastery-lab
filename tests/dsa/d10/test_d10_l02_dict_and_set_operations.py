import pytest


def test_count_and_group(impl):
    assert impl.count_words(["a", "b", "a"]) == {"a": 2, "b": 1}
    assert impl.count_words([]) == {}
    groups = impl.group_by_length(["hi", "a", "me", "ok"])
    assert groups == {2: ["hi", "me", "ok"], 1: ["a"]}
    assert type(groups) is dict


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [([3, 1, 3, 2], [2, 3], [3, 2]), ([1], [2], []), ([], [1], []), ([5, 5], [5, 5], [5])],
)
def test_common_items(impl, first, second, expected):
    assert impl.common_items(first, second) == expected


def test_keep_first(impl):
    assert impl.keep_first([("a", "1"), ("b", "2"), ("a", "3")]) == {"a": "1", "b": "2"}


@pytest.mark.parametrize(
    ("value", "hashable"),
    [
        (1, True),
        ("x", True),
        ((1, 2), True),
        (([],), False),
        ([1], False),
        ({1}, False),
        (frozenset({1}), True),
        ({}, False),
    ],
)
def test_is_hashable(impl, value, hashable):
    assert impl.is_hashable(value) is hashable


@pytest.mark.parametrize("result", [None, 0, "value"])
def test_cached_computes_once_even_for_falsy_values(impl, result):
    seen = []

    def compute(key):
        seen.append(key)
        return result

    cache = {}
    assert impl.cached(cache, "k", compute) == result
    assert impl.cached(cache, "k", compute) == result
    assert seen == ["k"]
