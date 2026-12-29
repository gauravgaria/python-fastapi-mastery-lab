import pytest


@pytest.mark.parametrize(
    ("text", "expected"),
    [("hello", "l"), ("abba", "a"), ("baab", "b"), ("a  b", " "), ("aAA", "A"), ("", None)],
)
def test_most_frequent_char(impl, text, expected):
    assert impl.most_frequent_char(text) == expected
