import pytest

from tests.dsa.helpers import is_recursive

VERSIONS = ["sum_recursive", "sum_iterative", "sum_formula"]


@pytest.mark.parametrize("name", VERSIONS)
def test_small_values(impl, name):
    for n in range(0, 60):
        assert getattr(impl, name)(n) == sum(range(n + 1))


@pytest.mark.parametrize("name", VERSIONS)
def test_negative(impl, name):
    with pytest.raises(ValueError):
        getattr(impl, name)(-1)


def test_formula_is_exact_for_huge_n(impl):
    n = 10**20
    assert impl.sum_formula(n) == 5000000000000000000050000000000000000000


def test_recursive_version_recurses(impl):
    assert impl.sum_recursive(3) == 6
    assert is_recursive(impl.sum_recursive)
