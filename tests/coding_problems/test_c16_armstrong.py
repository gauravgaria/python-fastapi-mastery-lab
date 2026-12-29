import pytest


@pytest.mark.parametrize("number", [0, 1, 9, 153, 370, 371, 407, 9474])
def test_armstrong_numbers_are_recognised(impl, number):
    assert impl.is_armstrong(number) is True


@pytest.mark.parametrize("number", [10, 100, 154, 9475, -153])
def test_other_numbers_are_rejected(impl, number):
    assert impl.is_armstrong(number) is False


def test_listing(impl):
    assert impl.armstrong_numbers(200) == [*range(10), 153]
    assert impl.armstrong_numbers(0) == [0]
    assert impl.armstrong_numbers(-1) == []
