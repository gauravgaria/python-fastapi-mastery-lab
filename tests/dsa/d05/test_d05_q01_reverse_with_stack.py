import pytest

from tests.dsa.helpers import calls, method_calls, uses_slicing


@pytest.mark.parametrize("text", ["abc", "", "x", "a b a", "h\u00e9llo"])
def test_reverse_with_stack(impl, text):
    assert impl.reverse_with_stack(text) == text[::-1]
    assert "reversed" not in calls(impl.reverse_with_stack)
    assert "reverse" not in method_calls(impl.reverse_with_stack)
    assert not uses_slicing(impl.reverse_with_stack)
