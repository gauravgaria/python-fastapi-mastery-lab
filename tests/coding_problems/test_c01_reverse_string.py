import pytest


@pytest.mark.parametrize(
    ("text", "expected"),
    [("abc", "cba"), ("", ""), ("a", "a"), ("a b!", "!b a"), ("héllo", "olléh")],
)
def test_reverse_string(impl, text, expected):
    assert impl.reverse_string(text) == expected
