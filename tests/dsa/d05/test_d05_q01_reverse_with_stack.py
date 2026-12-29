import pytest

from tests.dsa.helpers import calls, uses_slicing


@pytest.mark.parametrize("text", ["abc", "", "x", "a b a", "h\u00e9llo"])
def test_reverse_with_stack(impl, text):
    assert impl.reverse_with_stack(text) == text[::-1]
    assert not calls(impl.reverse_with_stack) & {"reversed", "reverse"}
    assert not uses_slicing(impl.reverse_with_stack)
