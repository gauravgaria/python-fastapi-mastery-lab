import pytest

from tests.dsa.helpers import calls, is_recursive


@pytest.mark.parametrize(
    ("number", "digits"),
    [(0, 1), (7, 1), (10, 2), (-7, 1), (-1234, 4), (999999, 6), (10**99, 100)],
)
def test_count_digits(impl, number, digits):
    assert impl.count_digits(number) == digits
    assert is_recursive(impl.count_digits)
    assert not calls(impl.count_digits) & {"str", "len", "log", "log10", "repr", "format"}
