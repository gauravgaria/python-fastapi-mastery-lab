import pytest


@pytest.mark.parametrize("number", [2, 3, 5, 97, 7919, 999_999_999_989])
def test_primes(impl, number):
    assert impl.is_prime(number) is True


@pytest.mark.parametrize("number", [-7, 0, 1, 4, 9, 25, 91, 999_983**2])
def test_non_primes(impl, number):
    assert impl.is_prime(number) is False
