import pytest


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (48, 18, 6),
        (18, 48, 6),
        (-8, 12, 4),
        (8, -12, 4),
        (0, 5, 5),
        (5, 0, 5),
        (0, 0, 0),
        (7, 13, 1),
    ],
)
def test_gcd(impl, a, b, expected):
    assert impl.gcd(a, b) == expected


def test_large_values(impl):
    assert impl.gcd(2**100, 2**60) == 2**60
