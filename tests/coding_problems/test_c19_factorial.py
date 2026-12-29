import pytest


@pytest.mark.parametrize(("n", "expected"), [(0, 1), (1, 1), (5, 120), (10, 3_628_800)])
def test_factorial(impl, n, expected):
    assert impl.factorial(n) == expected


def test_large_input_does_not_hit_the_recursion_limit(impl):
    assert impl.factorial(2000) % 10**400 == 0


@pytest.mark.parametrize(("n", "error"), [(-1, ValueError), (2.0, TypeError), (True, TypeError)])
def test_invalid_input(impl, n, error):
    with pytest.raises(error):
        impl.factorial(n)
