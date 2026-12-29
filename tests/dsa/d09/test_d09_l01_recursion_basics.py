import pytest

from tests.dsa.helpers import calls, is_recursive


@pytest.mark.parametrize("values", [[], [5], [1, 2, 3], [-2, 2, 7]])
def test_sums(impl, values):
    assert impl.recursive_sum(values) == sum(values)
    assert impl.iterative_sum(values) == sum(values)
    assert is_recursive(impl.recursive_sum)
    assert "sum" not in calls(impl.recursive_sum) | calls(impl.iterative_sum)


def test_call_trace(impl):
    assert impl.call_trace(0) == ["base 0"]
    assert impl.call_trace(2) == ["enter 2", "enter 1", "base 0", "exit 1", "exit 2"]
    with pytest.raises(ValueError):
        impl.call_trace(-1)


@pytest.mark.parametrize(
    ("value", "depth", "flat"),
    [
        ([], 1, []),
        ([1, 2], 1, [1, 2]),
        ([1, [2, [3]], 4], 3, [1, 2, 3, 4]),
        ([[], [[]], 5], 3, [5]),
    ],
)
def test_nested(impl, value, depth, flat):
    assert impl.nesting_depth(value) == depth
    assert impl.flatten(value) == flat
    assert impl.flatten_iterative(value) == flat


def test_depth_of_an_integer(impl):
    assert impl.nesting_depth(7) == 0


def test_iterative_flatten_beyond_the_recursion_limit(impl):
    nested = [0]
    for _ in range(10_000):
        nested = [nested, 1]
    assert impl.flatten_iterative(nested) == [0] + [1] * 10_000
