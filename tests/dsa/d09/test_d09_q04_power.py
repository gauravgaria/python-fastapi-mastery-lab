import pytest

from tests.dsa.helpers import calls, is_recursive

VERSIONS = ["power", "fast_power"]


class Counted:
    """A number that counts the multiplications made with it."""

    operations = 0

    def __init__(self, value):
        self.value = value

    def __mul__(self, other):
        Counted.operations += 1
        return Counted(self.value * getattr(other, "value", other))

    __rmul__ = __mul__


@pytest.mark.parametrize("name", VERSIONS)
@pytest.mark.parametrize(
    ("base", "exponent", "expected"),
    [(2, 10, 1024), (2, -2, 0.25), (5, 0, 1), (0, 0, 1), (0, 3, 0), (-3, 3, -27), (-3, 2, 9)],
)
def test_power(impl, name, base, exponent, expected):
    function = getattr(impl, name)
    assert function(base, exponent) == expected
    assert is_recursive(function)
    assert "pow" not in calls(function)


@pytest.mark.parametrize("name", VERSIONS)
def test_zero_to_a_negative_power(impl, name):
    with pytest.raises(ZeroDivisionError):
        getattr(impl, name)(0, -1)


def test_squaring_needs_few_multiplications(impl):
    Counted.operations = 0
    assert impl.fast_power(Counted(3), 500).value == 3**500
    assert Counted.operations <= 2 * 9
