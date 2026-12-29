import math

import pytest

from tests.dsa.helpers import CountingSequence


def test_constant_work(impl):
    values = CountingSequence(range(10_000))
    assert impl.first_item(values) == (0, 1)
    assert values.reads == 1
    assert impl.first_item([]) == (None, 0)


@pytest.mark.parametrize(
    ("values", "target", "expected"),
    [
        ([7, 8, 9], 7, (0, 1)),
        ([7, 8, 9], 9, (2, 3)),
        ([7, 8, 9], 1, (-1, 3)),
        ([5, 5], 5, (0, 1)),
        ([], 1, (-1, 0)),
    ],
)
def test_search_best_and_worst_case(impl, values, target, expected):
    assert impl.search_with_count(values, target) == expected


@pytest.mark.parametrize("size", [0, 1, 4, 30])
def test_quadratic_pairs(impl, size):
    assert impl.pair_comparisons([0] * size) == math.comb(size, 2)


@pytest.mark.parametrize(("n", "steps"), [(1, 0), (2, 1), (8, 3), (9, 3), (1_000_000, 19)])
def test_logarithmic_halving(impl, n, steps):
    assert impl.halving_steps(n) == steps


@pytest.mark.parametrize(("n", "calls"), [(0, 1), (1, 1), (2, 3), (3, 5), (10, 177)])
def test_exponential_recursion(impl, n, calls):
    assert impl.branching_calls(n) == calls


@pytest.mark.parametrize(("appends", "copies"), [(0, 0), (1, 0), (2, 1), (5, 7), (1025, 2047)])
def test_amortized_doubling(impl, appends, copies):
    assert impl.doubling_copies(appends) == copies
    assert copies <= 2 * appends


@pytest.mark.parametrize("n", [1, 2, 7])
def test_average_case(impl, n):
    assert impl.expected_comparisons(n) == pytest.approx(sum(range(1, n + 1)) / n)


@pytest.mark.parametrize(
    ("name", "argument"),
    [
        ("halving_steps", 0),
        ("branching_calls", -1),
        ("doubling_copies", -1),
        ("expected_comparisons", 0),
    ],
)
def test_invalid_sizes(impl, name, argument):
    with pytest.raises(ValueError):
        getattr(impl, name)(argument)
