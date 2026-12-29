import pytest


@pytest.mark.parametrize(("first", "second"), [(1, "x"), (None, 0), (2, 2)])
def test_swap(impl, first, second):
    assert impl.swap(first, second) == (second, first)


def test_objects_are_not_copied(impl):
    first, second = [1], {2: 3}
    swapped_second, swapped_first = impl.swap(first, second)
    assert swapped_first is first and swapped_second is second
