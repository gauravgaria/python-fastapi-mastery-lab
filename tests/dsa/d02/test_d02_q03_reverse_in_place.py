import pytest

from tests.dsa.helpers import calls, method_calls, uses_slicing


@pytest.mark.parametrize("values", [[], [1], [1, 2], [1, 2, 3], [5, 5, 1, 9]])
def test_reverse_in_place(impl, values):
    expected = values[::-1]
    original = values
    assert impl.reverse_in_place(values) is None
    assert values is original and values == expected
    assert "reversed" not in calls(impl.reverse_in_place)
    assert "reverse" not in method_calls(impl.reverse_in_place)
    assert not uses_slicing(impl.reverse_in_place)
