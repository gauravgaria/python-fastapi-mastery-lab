import pytest

from tests.dsa.helpers import CountingSequence, calls, is_recursive, method_calls

SEARCHES = ["binary_search_iterative", "binary_search_recursive"]


@pytest.mark.parametrize("name", SEARCHES)
def test_every_target_and_gap(impl, name):
    search = getattr(impl, name)
    for size in range(8):
        values = [2 * i for i in range(size)]
        for target in range(-1, 2 * size + 1):
            expected = values.index(target) if target in values else -1
            assert search(values, target) == expected
    assert not calls(search) & {"bisect", "bisect_left", "bisect_right"}
    assert "index" not in method_calls(search)


@pytest.mark.parametrize("name", SEARCHES)
def test_duplicates_return_some_match(impl, name):
    values = [1, 3, 3, 3, 5]
    assert values[getattr(impl, name)(values, 3)] == 3


@pytest.mark.parametrize("name", SEARCHES)
@pytest.mark.parametrize("target", [0, 777_777, 999_999, -5])
def test_logarithmic_reads(impl, name, target):
    values = CountingSequence(range(1_000_000))
    assert getattr(impl, name)(values, target) == (target if target >= 0 else -1)
    assert values.reads <= 60


def test_recursive_version_recurses(impl):
    assert impl.binary_search_recursive([1], 1) == 0
    assert is_recursive(impl.binary_search_recursive)


@pytest.mark.parametrize(
    ("values", "target", "expected"),
    [([1, 3, 3, 5], 3, 1), ([1, 3], 0, 0), ([1, 3], 9, 2), ([1, 3], 2, 1), ([], 1, 0)],
)
def test_insertion_point(impl, values, target, expected):
    assert impl.insertion_point(values, target) == expected
